"""Join coverage.py dynamic contexts (per-test line coverage) to Python functions via ast."""

import ast
import os
from collections import defaultdict

from coverage import CoverageData
from coverage.parser import PythonParser

MODULE_LEVEL = "<module>"


def function_spans(source: str) -> list[tuple[str, int, int]]:
    """Return (qualname, start, end) for every function/method, innermost listed after outer."""
    spans = []

    def walk(node, prefix):
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                name = f"{prefix}{child.name}"
                spans.append((name, child.lineno, child.end_lineno))
                walk(child, name + ".")
            elif isinstance(child, ast.ClassDef):
                walk(child, f"{prefix}{child.name}.")
            else:
                walk(child, prefix)

    walk(ast.parse(source), "")
    return spans


def line_to_function(spans, lines):
    """Map each line to the innermost enclosing function (or MODULE_LEVEL)."""
    out = {}
    for ln in lines:
        best = None
        for name, start, end in spans:
            if start <= ln <= end and (best is None or (end - start) < (best[2] - best[1])):
                best = (name, start, end)
        out[ln] = best[0] if best else MODULE_LEVEL
    return out


def strip_phase(context: str) -> tuple[str, str]:
    """'tests/t.py::test_x|run' -> ('tests/t.py::test_x', 'run'). Empty context -> ('', '')."""
    if "|" in context:
        nodeid, phase = context.rsplit("|", 1)
        return nodeid, phase
    return context, ""


def build_functions(coverage_file: str, repo: str, src_files: list[str]) -> dict:
    """For each src file, return {function_id: {...}} including functions with zero coverage.

    function_id is 'relpath.py::qualname'. Tests are attributed only through the 'run' phase;
    setup/teardown-only coverage is listed separately as 'setup_tests' (fixture-incidental).
    """
    data = CoverageData(basename=coverage_file)
    data.read()
    measured = {os.path.relpath(f, repo): f for f in data.measured_files()}
    functions = {}
    for rel in sorted(src_files):
        with open(os.path.join(repo, rel)) as fh:
            source = fh.read()
        parser = PythonParser(text=source, filename=rel)
        parser.parse_source()
        statements = parser.statements
        spans = function_spans(source)
        by_line = line_to_function(spans, statements)
        def_lines = {name: start for name, start, _ in spans}
        ctx_by_line = data.contexts_by_lineno(measured[rel]) if rel in measured else {}
        per_fn = defaultdict(lambda: {"total": 0, "covered": 0, "tests": set(), "setup_tests": set()})
        for ln in statements:
            fn = by_line[ln]
            rec = per_fn[fn]
            if def_lines.get(fn) == ln:
                continue  # the `def` line runs at import time; it says nothing about testing the body
            rec["total"] += 1
            ctxs = [c for c in ctx_by_line.get(ln, []) if c]
            if ctxs:
                rec["covered"] += 1
            for c in ctxs:
                nodeid, phase = strip_phase(c)
                (rec["tests"] if phase == "run" else rec["setup_tests"]).add(nodeid)
        ordered = [(n, s, e) for n, s, e in spans] + [(MODULE_LEVEL, 1, source.count("\n") + 1)]
        for name, start, end in ordered:
            rec = per_fn.get(name)
            if rec is None:
                continue
            functions[f"{rel}::{name}"] = {
                "file": rel,
                "name": name,
                "lines": [start, end],
                "total_lines": rec["total"],
                "covered_lines": rec["covered"],
                "tests": sorted(rec["tests"]),
                # ponytail: setup-only attribution kept only when it is the *only* coverage; otherwise
                # session fixtures make every function list every test and the file balloons.
                "setup_tests": sorted(rec["setup_tests"] - rec["tests"]) if not rec["tests"] else [],
            }
    return functions
