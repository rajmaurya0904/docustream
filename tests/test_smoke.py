"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import docustream


def test_version_is_set() -> None:
    assert docustream.__version__
