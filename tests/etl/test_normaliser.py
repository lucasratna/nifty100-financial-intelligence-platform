from src.etl.normaliser import normalize_year
from src.etl.normaliser import normalize_ticker


def test_year_integer():
    assert normalize_year(2023) == 2023


def test_year_string():
    assert normalize_year("2022") == 2022


def test_year_fy():
    assert normalize_year("FY2021") == 2021


def test_ticker_spaces():
    assert normalize_ticker(" tcs ") == "TCS"


def test_ticker_ns():
    assert normalize_ticker("INFY.NS") == "INFY"


def test_ticker_bo():
    assert normalize_ticker("RELIANCE.BO") == "RELIANCE"