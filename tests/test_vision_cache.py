from exam_orchestra.vision import FigureCache


def test_cache_persists_each_entry(tmp_path):
    c = FigureCache(tmp_path / "f.json")
    c.put("a.pdf#3", "an ER diagram")
    assert FigureCache(tmp_path / "f.json").get("a.pdf#3") == "an ER diagram"
