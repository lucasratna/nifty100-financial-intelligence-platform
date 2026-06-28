import pytest
from src.etl.normaliser import normalize_ticker


def test_ticker_normal():
    assert normalize_ticker("TCS") == "TCS"


def test_ticker_spaces():
    assert normalize_ticker("  TCS  ") == "TCS"


def test_ticker_ns():
    assert normalize_ticker("TCS.NS") == "TCS"


def test_ticker_bo():
    assert normalize_ticker("TCS.BO") == "TCS"


def test_ticker_lowercase():
    assert normalize_ticker("tcs") == "TCS"


def test_ticker_mixed():
    assert normalize_ticker("TcS") == "TCS"


def test_ticker_none():
    assert normalize_ticker(None) is None


def test_ticker_empty():
    assert normalize_ticker("") == ""


def test_ticker_spaces_only():
    assert normalize_ticker("     ") == ""


def test_ticker_infy():
    assert normalize_ticker("INFY.NS") == "INFY"


def test_ticker_hdfc():
    assert normalize_ticker("HDFCBANK.BO") == "HDFCBANK"


def test_ticker_reliance():
    assert normalize_ticker("reliance.ns") == "RELIANCE"


def test_ticker_upper():
    assert normalize_ticker("WIPRO") == "WIPRO"


def test_ticker_numbers():
    assert normalize_ticker("ABC123.NS") == "ABC123"


def test_ticker_special():
    assert normalize_ticker("LT.BO") == "LT"