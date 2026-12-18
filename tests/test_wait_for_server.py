"""A dropped connection must pause the run and resend the same request, not fail it."""
import socket
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

import httpx2 as httpx
import pytest

from exam_orchestra.llm import WaitForServer


class Ok(BaseHTTPRequestHandler):
    def do_POST(self):
        body = self.rfile.read(int(self.headers["Content-Length"]))
        self.send_response(200)
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


def test_waits_until_server_is_back_and_resends_same_request():
    port = free_port()
    servers = []

    def start_later():
        time.sleep(1.0)
        srv = HTTPServer(("127.0.0.1", port), Ok)
        servers.append(srv)
        srv.serve_forever()

    threading.Thread(target=start_later, daemon=True).start()
    client = httpx.Client(transport=WaitForServer(max_wait_s=20, poll_s=0.2))
    r = client.post(f"http://127.0.0.1:{port}/x", content=b"same request")
    assert r.status_code == 200 and r.content == b"same request"
    servers[0].shutdown()


def test_gives_up_after_max_wait():
    client = httpx.Client(transport=WaitForServer(max_wait_s=0.4, poll_s=0.2))
    with pytest.raises(httpx.ConnectError):
        client.post(f"http://127.0.0.1:{free_port()}/x", content=b"x")


def test_hung_link_is_treated_as_down_and_request_resent():
    """Tunnel process alive but link dead: the server accepts, then never answers (a timeout)."""
    port = free_port()
    hang = socket.socket()
    hang.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    hang.bind(("127.0.0.1", port))
    hang.listen()
    t = WaitForServer(max_wait_s=20, poll_s=0.2, probe_timeout_s=0.3)
    state = {"probes": 0}
    real_alive = t._alive

    def alive(req):
        state["probes"] += 1
        if state["probes"] < 3:
            return False
        hang.close()  # link comes back: a real server takes over the port
        srv = HTTPServer(("127.0.0.1", port), Ok)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        state["srv"] = srv
        return real_alive(req)

    t._alive = alive
    client = httpx.Client(transport=t, timeout=0.5)
    r = client.post(f"http://127.0.0.1:{port}/x", content=b"same request")
    assert r.content == b"same request" and state["probes"] >= 3
    state["srv"].shutdown()


def test_slow_but_alive_server_still_raises_timeout():
    port = free_port()
    hang = socket.socket()
    hang.bind(("127.0.0.1", port))
    hang.listen()
    t = WaitForServer(max_wait_s=20, poll_s=0.2)
    t._alive = lambda req: True
    with pytest.raises(httpx.TimeoutException):
        httpx.Client(transport=t, timeout=0.3).post(f"http://127.0.0.1:{port}/x", content=b"x")
    hang.close()
