def test_year_none():
    assert normalize_year(None) is None

def test_year_with_spaces():
    assert normalize_year(" 2020 ") == 2020

def test_year_invalid():
    assert normalize_year("ABC") is None

def test_year_fy_format():
    assert normalize_year("FY2019") == 2019

def test_ticker_lowercase():
    assert normalize_ticker("infy") == "INFY"

def test_ticker_mixed_case():
    assert normalize_ticker("ReLiAnCe") == "RELIANCE"

def test_ticker_none():
    assert normalize_ticker(None) is None

def test_ticker_spaces():
    assert normalize_ticker("  hdfc  ") == "HDFC"