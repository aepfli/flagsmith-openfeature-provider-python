# The conformance suite in tests/tck needs openfeature-tck, which is not on PyPI yet: see the
# README. Without it, plain `pytest` leaves the folder out.
try:
    import openfeature.contrib.tools.tck  # noqa: F401
except ImportError:
    collect_ignore = ["tck"]
