from src.analytics.ratios import *

# ---------- Day 08 ----------

def test_net_profit_margin_normal():
    assert net_profit_margin(200,1000)==20.0

def test_net_profit_margin_zero_sales():
    assert net_profit_margin(100,0) is None

def test_net_profit_margin_negative_profit():
    assert net_profit_margin(-100,1000)==-10.0

def test_operating_profit_margin():
    assert operating_profit_margin(300,1000)==30.0

def test_return_on_equity():
    assert return_on_equity(100,400,100)==20.0

def test_return_on_equity_negative():
    assert return_on_equity(100,-100,50) is None

def test_roce():
    assert return_on_capital_employed(200,400,100,500)==20.0

def test_roa():
    assert return_on_assets(100,1000)==10.0


# ---------- Day 09 ----------

def test_debt_to_equity():
    assert debt_to_equity(100,300,200)==0.2

def test_debt_free():
    assert debt_to_equity(0,300,200)==0

def test_interest_coverage():
    assert interest_coverage_ratio(100,20,20)==6.0

def test_interest_zero():
    assert interest_coverage_ratio(100,20,0) is None

def test_icr_label():
    assert icr_label(None)=="Debt Free"

def test_high_leverage():
    assert high_leverage_flag(6,"IT")==True

def test_net_debt():
    assert net_debt(500,150)==350

def test_asset_turnover():
    assert asset_turnover(1000,500)==2.0