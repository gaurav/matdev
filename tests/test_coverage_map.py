from matdev.coverage_map import function_spans, line_to_function, strip_phase, MODULE_LEVEL

SRC = '''\
import os

class A:
    def m(self):
        def inner():
            return 1
        return inner()

async def top():
    pass

X = 1
'''


def test_function_spans_nested_and_async():
    spans = function_spans(SRC)
    assert spans == [("A.m", 4, 7), ("A.m.inner", 5, 6), ("top", 9, 10)]


def test_line_to_function_picks_innermost():
    m = line_to_function(function_spans(SRC), [1, 4, 6, 7, 10, 12])
    assert m == {1: MODULE_LEVEL, 4: "A.m", 6: "A.m.inner", 7: "A.m", 10: "top", 12: MODULE_LEVEL}


def test_strip_phase():
    assert strip_phase("tests/t.py::test_x[a|b]|run") == ("tests/t.py::test_x[a|b]", "run")
    assert strip_phase("tests/t.py::test_x|setup") == ("tests/t.py::test_x", "setup")
    assert strip_phase("") == ("", "")
