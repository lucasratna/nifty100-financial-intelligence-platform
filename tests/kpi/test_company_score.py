from src.analytics.company_score import (
    profitability_score,
    growth_score,
    financial_strength_score,
    overall_score,
    company_rating,
)


# ==========================================
# Profitability Score
# ==========================================

def test_profitability_high():
    assert profitability_score(25, 24, 22) == 100


def test_profitability_medium():
    assert profitability_score(16, 17, 12) == 75


def test_profitability_low():
    assert profitability_score(5, 8, 2) == 25


# ==========================================
# Growth Score
# ==========================================

def test_growth_high():
    assert growth_score(25, 22) == 100


def test_growth_medium():
    assert growth_score(12, 15) == 70


def test_growth_low():
    assert growth_score(5, 3) == 40


# ==========================================
# Financial Strength
# ==========================================

def test_strength_high():
    assert financial_strength_score(0.5, 8, "High Quality") == 100


def test_strength_medium():
    assert financial_strength_score(1.5, 3, "Moderate") == 65


def test_strength_low():
    assert financial_strength_score(3.5, 1, "Poor") == 30


# ==========================================
# Overall Score
# ==========================================

def test_overall_score():
    assert overall_score(100, 80, 60) == 80.0


# ==========================================
# Ratings
# ==========================================

def test_rating_outstanding():
    assert company_rating(95) == "Outstanding"


def test_rating_excellent():
    assert company_rating(85) == "Excellent"


def test_rating_good():
    assert company_rating(75) == "Good"


def test_rating_average():
    assert company_rating(65) == "Average"


def test_rating_weak():
    assert company_rating(45) == "Weak"


def test_rating_poor():
    assert company_rating(25) == "Poor"