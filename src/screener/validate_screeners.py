from src.screener.engine import ScreenerEngine

engine = ScreenerEngine()

PRESETS = [
    "quality_compounder",
    "value_pick",
    "growth_accelerator",
    "dividend_champion",
    "debt_free_bluechip",
    "turnaround_watch",
]

print("=" * 70)
print("SPRINT 3 - SCREENER VALIDATION")
print("=" * 70)

summary = []

for preset in PRESETS:

    print("\n" + "=" * 70)
    print(f"PRESET : {preset}")
    print("=" * 70)

    try:

        df = engine.apply_filters(preset)

        company_count = len(df)

        print(f"Companies Returned : {company_count}")

        display_cols = [
            "company_id",
            "year",
            "return_on_equity_pct",
            "return_on_capital_employed_pct",
            "debt_to_equity",
            "revenue_cagr_5yr",
            "pat_cagr_5yr",
            "free_cash_flow",
            "composite_quality_score",
        ]

        display_cols = [
            c
            for c in display_cols
            if c in df.columns
        ]

        if company_count > 0:

            print("\nTop Companies\n")
            print(df[display_cols].head(10).to_string(index=False))

        else:

            print("\nNo companies matched this screener.")

        if 5 <= company_count <= 50:

            status = "PASS"

        else:

            status = "WARNING"

        summary.append(
            {
                "Preset": preset,
                "Companies": company_count,
                "Status": status,
            }
        )

        print(f"\nValidation Status : {status}")

    except Exception as e:

        print(f"\nERROR : {e}")

        summary.append(
            {
                "Preset": preset,
                "Companies": 0,
                "Status": "ERROR",
            }
        )

engine.close()

print("\n")
print("=" * 70)
print("SUMMARY")
print("=" * 70)

for item in summary:

    print(
        f"{item['Preset']:<30}"
        f"{item['Companies']:>5} companies   "
        f"{item['Status']}"
    )

print("\nValidation Completed Successfully.")