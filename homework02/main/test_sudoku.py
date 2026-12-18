"""Wrapper to run tests from homework02."""

import pathlib
import unittest


def load_tests(
    loader: unittest.TestLoader,
    _tests: unittest.TestSuite,
    _pattern: str,
) -> unittest.TestSuite:
    """Load tests from the homework02 directory."""
    start_dir = str(
        pathlib.Path(__file__).resolve().parent.parent / "homework02"
    )
    return loader.discover(start_dir)
