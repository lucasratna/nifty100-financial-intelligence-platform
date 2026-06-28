import pytest
from src.etl.normaliser import normalize_year


def test_year_integer():
    assert normalize_year(2024) == 2024


def test_year_string():
    assert normalize_year("2023") == 2023


def test_year_mar():
    assert normalize_year("Mar 2022") == 2022


def test_year_dec():
    assert normalize_year("Dec 2019") == 2019


def test_year_fy():
    assert normalize_year("FY2021") == 2021


def test_year_spaces():
    assert normalize_year("   2020   ") == 2020


def test_year_text():
    assert normalize_year("Year 2018") == 2018


def test_year_none():
    assert normalize_year(None) is None


def test_year_empty():
    assert normalize_year("") is None


def test_year_invalid():
    assert normalize_year("ABC") is None


def test_year_dash():
    assert normalize_year("FY-2024") == 2024


def test_year_multiple():
    assert normalize_year("2020-2021") == 2020


def test_year_slash():
    assert normalize_year("2022/23") == 2022


def test_year_decimal():
    assert normalize_year("2021.0") == 2021


def test_year_lowercase():
    assert normalize_year("fy2025") == 2025


def test_year_newline():
    assert normalize_year("\n2022\n") == 2022


def test_year_tab():
    assert normalize_year("\t2023") == 2023


def test_year_random():
    assert normalize_year("Report 2026 Final") == 2026


def test_year_zero():
    assert normalize_year("0000") == 0


def test_year_no_digits():
    assert normalize_year("Financial Year") is None