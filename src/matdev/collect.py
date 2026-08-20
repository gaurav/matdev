"""pytest plugin: dump every collected test's metadata (and outcome, if run) to JSON.

Loaded into the *target* repo's pytest with ``-p matdev.collect``; output path comes
from ``MATDEV_COLLECT_OUT``. Kept dependency-free so it works inside any pytest env.
"""

import json
import os
import inspect

import pytest

_items: dict[str, dict] = {}
_INTERNAL_FIXTURES = {"request"}


def pytest_itemcollected(item):
    # Fires before -m/-k deselection, so non-run tests are catalogued too.
    path, line, _ = item.location
    markers = [
        {"name": m.name, "args": [repr(a) for a in m.args]} if m.args else {"name": m.name}
        for m in item.iter_markers()
    ]
    fixtures = [f for f in getattr(item, "fixturenames", []) if f not in _INTERNAL_FIXTURES]
    func = getattr(item, "obj", None)
    doc = inspect.getdoc(func) if func else None
    _items[item.nodeid] = {
        "file": path,
        "line": (line or 0) + 1,
        "name": item.name,
        "docstring": doc,
        "markers": markers,
        "fixtures": fixtures,
        "ran": False,
    }


def pytest_runtest_logreport(report):
    rec = _items.get(report.nodeid)
    if rec is None:
        return
    if report.when == "call" or (report.when == "setup" and report.outcome != "passed"):
        rec["ran"] = True
        rec["outcome"] = report.outcome
        rec["duration_s"] = round(rec.get("duration_s", 0) + report.duration, 3)


def pytest_sessionfinish(session, exitstatus):
    out = os.environ.get("MATDEV_COLLECT_OUT")
    if out:
        with open(out, "w") as fh:
            json.dump(_items, fh, indent=1, sort_keys=True)
