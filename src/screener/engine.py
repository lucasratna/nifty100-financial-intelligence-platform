import sqlite3
import pandas as pd
import yaml

from src.screener.scoring import calculate_quality_score


class ScreenerEngine:

    def __init__(
        self,
        db_path="nifty100.db",
        config_path="config/screener_config.yaml",
    ):

        self.conn = sqlite3.connect(db_path)

        with open(config_path, "r") as file:
            self.config = yaml.safe_load(file)

        self.df = pd.read_sql(
            """
            SELECT *
            FROM financial_ratios_final
            """,
            self.conn,
        )

    # ==========================================================
    # Apply Filters
    # ==========================================================

    def apply_filters(self, preset):

        if preset not in self.config:
            raise ValueError(f"Preset '{preset}' not found.")

        df = self.df.copy()

        rules = self.config[preset]

        for key, value in rules.items():

            if key == "roe_min":

                df = df[
                    df["return_on_equity_pct"] >= value
                ]

            elif key == "debt_to_equity_max":

                df = df[
                    df["debt_to_equity"] <= value
                ]

            elif key == "revenue_cagr_5yr_min":

                df = df[
                    df["revenue_cagr_5yr"] >= value
                ]

            elif key == "revenue_cagr_3yr_min":

                df = df[
                    df["revenue_cagr_3yr"] >= value
                ]

            elif key == "pat_cagr_5yr_min":

                df = df[
                    df["pat_cagr_5yr"] >= value
                ]

            elif key == "free_cash_flow_min":

                df = df[
                    df["free_cash_flow"] >= value
                ]

            elif key == "sales_min":

                # Sales metric not yet available
                pass

            elif key == "pe_max":

                # PE Ratio not available yet
                pass

            elif key == "pb_max":

                # PB Ratio not available yet
                pass

            elif key == "dividend_yield_min":

                # Dividend Yield not available yet
                pass

            elif key == "dividend_payout_max":

                # Dividend Payout not available yet
                pass

        # ==========================================
        # Composite Quality Score
        # ==========================================

        df = calculate_quality_score(df)

        df = df.sort_values(
            "composite_quality_score",
            ascending=False
        )

        return df

    # ==========================================================
    # Close Connection
    # ==========================================================

    def close(self):
        self.conn.close()


# ==============================================================
# Demo
# ==============================================================

if __name__ == "__main__":

    engine = ScreenerEngine()

    presets = [

        "quality_compounder",
        "value_pick",
        "growth_accelerator",
        "dividend_champion",
        "debt_free_bluechip",
        "turnaround_watch",

    ]

    for preset in presets:

        result = engine.apply_filters(preset)

        print("\n" + "=" * 70)
        print(preset.upper())
        print("=" * 70)

        print(f"Companies Returned : {len(result)}")

        columns = [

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

        available_columns = [

            col
            for col in columns
            if col in result.columns

        ]

        print(result[available_columns].head(10))

    engine.close()

    print("\n========================================")
    print(" Screener Engine Working Successfully ")
    print("========================================")