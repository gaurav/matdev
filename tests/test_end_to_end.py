"""Run matdev against a tiny throwaway repo and check the catalog."""
import json
import subprocess
import sys
import os

FAKE = {
    "src/__init__.py": "",
    "src/calc.py": "def add(a, b):\n    return a + b\n\n\ndef sub(a, b):\n    return a - b\n",
    "tests/test_calc.py": (
        "import pytest\nfrom src.calc import add\n\n"
        "@pytest.fixture\ndef two():\n    return add(1, 1)\n\n"
        "@pytest.mark.unit\ndef test_add(two):\n    'add should add'\n    assert add(two, 2) == 4\n"
    ),
    "pyproject.toml": "[tool.pytest.ini_options]\npythonpath=['.']\nmarkers=['unit: x']\n",
}


def test_catalog_on_fake_repo(tmp_path):
    for rel, body in FAKE.items():
        p = tmp_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body)
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    out = tmp_path / "cat"
    r = subprocess.run([sys.executable, "-m", "matdev.cli", "run", str(tmp_path), "--runner", sys.executable + " -m",
                        "--out", str(out), "--", "-m", "unit"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    cat = json.load(open(out / "catalog.json"))
    t = cat["tests"]["tests/test_calc.py::test_add"]
    assert t["ran"] and t["outcome"] == "passed" and t["docstring"] == "add should add"
    assert [m["name"] for m in t["markers"]] == ["unit"] and t["fixtures"] == ["two"]
    add = cat["functions"]["src/calc.py::add"]
    assert add["tests"] == ["tests/test_calc.py::test_add"] and add["covered_lines"] == add["total_lines"] == 1
    sub = cat["functions"]["src/calc.py::sub"]
    assert sub["tests"] == [] and sub["covered_lines"] == 0
    subprocess.run([sys.executable, "-m", "matdev.cli", "report", str(out)], check=True)
    assert "src/calc.py::sub" in (out / "README.md").read_text()
    assert (out / "index.html").exists() and (out / "tests.md").exists()
    # issue drafting works for both function and module ids
    r = subprocess.run([sys.executable, "-m", "matdev.cli", "issue", str(out), "src/calc.py::sub"], capture_output=True, text=True, check=True)
    assert r.stdout.startswith("gh issue create --repo ") and "'Add tests for src/calc.py::sub'" in r.stdout
    r = subprocess.run([sys.executable, "-m", "matdev.cli", "issue", str(out), "src/calc.py"], capture_output=True, text=True, check=True)
    assert "- `sub`" in r.stdout and "- `add`" not in r.stdout
