"""Запуск тестов из homework02 без конфликта имен."""
import pathlib
import unittest

def load_tests(loader, tests, pattern):
    root = str(pathlib.Path(__file__).resolve().parent.parent)
    start = str(pathlib.Path(root) / "homework02")
    return loader.discover(start_dir=start, top_level_dir=root)
