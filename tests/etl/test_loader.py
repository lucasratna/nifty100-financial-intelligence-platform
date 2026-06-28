import tempfile
import pandas as pd

from src.etl.loader import ExcelLoader


def test_empty_folder():

    with tempfile.TemporaryDirectory() as temp:

        loader = ExcelLoader(temp)

        assert loader.list_files() == []


def test_missing_file():

    with tempfile.TemporaryDirectory() as temp:

        loader = ExcelLoader(temp)

        try:
            loader.load_file("abc.csv")
            assert False

        except FileNotFoundError:
            assert True