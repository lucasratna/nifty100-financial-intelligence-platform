from src.analytics.cashflow_kpis import (
    free_cash_flow,
    cfo_quality_score,
    capex_intensity,
    capex_label,
    fcf_conversion_rate,
    capital_allocation_pattern,
)


# ---------------------------------
# Free Cash Flow
# ---------------------------------

def test_free_cash_flow():
    assert free_cash_flow(1000, -300) == 700


# ---------------------------------
# CFO Quality Score
# ---------------------------------

def test_cfo_quality_high():
    assert cfo_quality_score(120, 100) == "High Quality"


def test_cfo_quality_moderate():
    assert cfo_quality_score(70, 100) == "Moderate"


def test_cfo_quality_low():
    assert cfo_quality_score(20, 100) == "Accrual Risk"


def test_cfo_quality_zero_pat():
    assert cfo_quality_score(100, 0) is None


# ---------------------------------
# CapEx Intensity
# ---------------------------------

def test_capex_intensity():
    assert capex_intensity(-50, 1000) == 5.0


def test_capex_zero_sales():
    assert capex_intensity(-50, 0) is None


def test_capex_label():
    assert capex_label(2.5) == "Asset Light"
    assert capex_label(5.0) == "Moderate"
    assert capex_label(10.0) == "Capital Intensive"


# ---------------------------------
# FCF Conversion
# ---------------------------------

def test_fcf_conversion():
    assert fcf_conversion_rate(500, 1000) == 50.0


def test_fcf_conversion_zero():
    assert fcf_conversion_rate(500, 0) is None


# ---------------------------------
# Capital Allocation Pattern
# ---------------------------------

def test_reinvestor():
    assert capital_allocation_pattern(100, -50, -20) == "Reinvestor"


def test_liquidating():
    assert capital_allocation_pattern(100, 50, -20) == "Liquidating Assets"


def test_distress():
    assert capital_allocation_pattern(-100, 50, 20) == "Distress Signal"


def test_growth_debt():
    assert capital_allocation_pattern(-100, -50, 20) == "Growth Funded by Debt"


def test_cash_accumulator():
    assert capital_allocation_pattern(100, 50, 20) == "Cash Accumulator"


def test_pre_revenue():
    assert capital_allocation_pattern(-100, -50, -20) == "Pre-Revenue"


def test_mixed():
    assert capital_allocation_pattern(100, -50, 20) == "Mixed"