"""Запуск тестов из папки homework02."""

import pathlib
import unittest


def load_tests(
    loader: unittest.TestLoader,
    standard_tests: unittest.TestSuite,
    pattern: str,
) -> unittest.TestSuite:
    """Загрузить тесты из homework02."""
    start_dir = str(pathlib.Path(__file__).resolve().parent.parent / "homework02")
    return loader.discover(start_dir, top_level_dir=start_dir)
