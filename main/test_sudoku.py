"""Запуск тестов из папки homework02."""

import pathlib
import unittest


def load_tests(
    loader: unittest.TestLoader,
    _tests: unittest.TestSuite,
    _pattern: str,
) -> unittest.TestSuite:
    """Найти и вернуть тесты из homework02."""
    start_dir = str(
        pathlib.Path(__file__).resolve().parent.parent / "homework02"
    )
    return loader.discover(start_dir, top_level_dir=start_dir)
