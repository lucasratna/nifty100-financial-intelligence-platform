"""
Company Scoring Engine
Sprint 2 - Day 15
"""


def profitability_score(roe, roce, npm):
    score = 0

    if roe is not None:
        if roe >= 20:
            score += 40
        elif roe >= 15:
            score += 30
        elif roe >= 10:
            score += 20
        else:
            score += 10

    if roce is not None:
        if roce >= 20:
            score += 40
        elif roce >= 15:
            score += 30
        elif roce >= 10:
            score += 20
        else:
            score += 10

    if npm is not None:
        if npm >= 20:
            score += 20
        elif npm >= 10:
            score += 15
        elif npm >= 5:
            score += 10
        else:
            score += 5

    return score


def growth_score(revenue_cagr, pat_cagr):
    score = 0

    if revenue_cagr is not None:
        if revenue_cagr >= 20:
            score += 50
        elif revenue_cagr >= 10:
            score += 35
        else:
            score += 20

    if pat_cagr is not None:
        if pat_cagr >= 20:
            score += 50
        elif pat_cagr >= 10:
            score += 35
        else:
            score += 20

    return score


def financial_strength_score(de_ratio, interest_coverage, cfo_quality):
    score = 0

    if de_ratio is not None:
        if de_ratio < 1:
            score += 40
        elif de_ratio < 2:
            score += 25
        else:
            score += 10

    if interest_coverage is not None:
        if interest_coverage >= 5:
            score += 30
        elif interest_coverage >= 2:
            score += 20
        else:
            score += 10

    if cfo_quality == "High Quality":
        score += 30
    elif cfo_quality == "Moderate":
        score += 20
    else:
        score += 10

    return score


def overall_score(profitability, growth, strength):
    return round((profitability + growth + strength) / 3, 2)


def company_rating(score):

    if score >= 90:
        return "Outstanding"

    elif score >= 80:
        return "Excellent"

    elif score >= 70:
        return "Good"

    elif score >= 60:
        return "Average"

    elif score >= 40:
        return "Weak"

    return "Poor"