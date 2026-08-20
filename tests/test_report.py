import json
from matdev.report import status
from matdev.label import ask


def fn(**kw):
    return {"total_lines": 3, "covered_lines": 0, "tests": [], "setup_tests": [], **kw}


def test_status_ladder():
    assert status(fn(total_lines=0)) == "empty"
    assert status(fn(tests=["t"])) == "tested"
    assert status(fn(setup_tests=["t"], covered_lines=3)) == "setup-only"
    assert status(fn(covered_lines=2)) == "import-only"
    assert status(fn()) == "untested"


def test_label_ask_extracts_json(monkeypatch):
    class R:
        returncode, stderr = 0, ""
        stdout = 'Sure! Here you go:\n```json\n{"a": "x", "b": "y"}\n```\n'
    monkeypatch.setattr("matdev.label.subprocess.run", lambda *a, **k: R())
    assert ask("p", "m") == {"a": "x", "b": "y"}
