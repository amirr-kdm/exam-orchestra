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
