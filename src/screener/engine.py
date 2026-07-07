import sqlite3
import pandas as pd
import yaml

from src.screener.scoring import calculate_quality_score


class ScreenerEngine:

    # ==========================================================
    # Constructor
    # ==========================================================

    def __init__(
        self,
        db_path="nifty100.db",
        config_path="config/screener_config.yaml",
    ):

        self.conn = sqlite3.connect(db_path)

        with open(config_path, "r") as file:
            self.config = yaml.safe_load(file)

        # ------------------------------------------------------
        # Financial Ratios
        # ------------------------------------------------------

        self.df = pd.read_sql(
            """
            SELECT *
            FROM financial_ratios_final
            """,
            self.conn,
        )

        # ------------------------------------------------------
        # Company Score
        # ------------------------------------------------------

        self.company_score = pd.read_sql(
            """
            SELECT *
            FROM company_score
            """,
            self.conn,
        )

        # ------------------------------------------------------
        # Companies
        # ------------------------------------------------------

        self.companies = pd.read_sql(
            """
            SELECT *
            FROM companies
            """,
            self.conn,
        )

        # ------------------------------------------------------
        # Peer Groups
        # ------------------------------------------------------

        self.peer = pd.read_sql(
            """
            SELECT *
            FROM peer_groups
            """,
            self.conn,
        )

        # ------------------------------------------------------
        # Merge Company Score
        # ------------------------------------------------------

        self.df = self.df.merge(
            self.company_score[
                [
                    "company_id",
                    "year",
                    "overall_score",
                ]
            ],
            on=["company_id", "year"],
            how="left",
        )

        self.df.rename(
            columns={
                "overall_score": "composite_quality_score"
            },
            inplace=True,
        )

        # ------------------------------------------------------
        # Merge Company Names
        # ------------------------------------------------------

        self.df = self.df.merge(
            self.companies[
                [
                    "id",
                    "company_name",
                ]
            ],
            left_on="company_id",
            right_on="id",
            how="left",
        )

        self.df.drop(
            columns=["id"],
            inplace=True,
        )

        # ------------------------------------------------------
        # Merge Peer Groups
        # ------------------------------------------------------

        self.df = self.df.merge(
            self.peer[
                [
                    "company_id",
                    "peer_group_name",
                ]
            ],
            on="company_id",
            how="left",
        )

    # ==========================================================
    # Helper Functions
    # ==========================================================

    def latest_data(self):

        latest = (
            self.df
            .sort_values("year")
            .groupby("company_id")
            .tail(1)
            .reset_index(drop=True)
        )

        return latest

    def normalize_year(self, df):

        latest = (
            df.sort_values("year")
              .groupby("company_id")
              .tail(1)
              .reset_index(drop=True)
        )

        return latest
            # ==========================================================
    # Apply Filters
    # ==========================================================

    def apply_filters(self, preset):

        if preset not in self.config:
            raise ValueError(f"Preset '{preset}' not found.")

        df = self.latest_data().copy()

        rules = self.config[preset]

        for key, value in rules.items():

            # --------------------------------------------------
            # Profitability
            # --------------------------------------------------

            if key == "roe_min":

                df = df[
                    df["return_on_equity_pct"] >= value
                ]

            elif key == "roce_min":

                df = df[
                    df["return_on_capital_employed_pct"] >= value
                ]

            elif key == "npm_min":

                df = df[
                    df["net_profit_margin_pct"] >= value
                ]

            elif key == "opm_min":

                df = df[
                    df["operating_profit_margin_pct"] >= value
                ]

            # --------------------------------------------------
            # Growth
            # --------------------------------------------------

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

            elif key == "eps_cagr_5yr_min":

                df = df[
                    df["eps_cagr_5yr"] >= value
                ]

            # --------------------------------------------------
            # Cash Flow
            # --------------------------------------------------

            elif key == "free_cash_flow_min":

                df = df[
                    df["free_cash_flow"] >= value
                ]

            # --------------------------------------------------
            # Debt To Equity
            # --------------------------------------------------

            elif key == "debt_to_equity_max":

                financial_groups = [
                    "Private Banks",
                    "Public Sector Banks",
                    "Life Insurance",
                    "Consumer Finance",
                ]

                financial_df = df[
                    df["peer_group_name"].isin(financial_groups)
                ]

                non_financial = df[
                    ~df["peer_group_name"].isin(financial_groups)
                ]

                non_financial = non_financial[
                    (
                        non_financial["debt_to_equity"] <= value
                    )
                    |
                    (
                        non_financial["debt_to_equity"].isna()
                    )
                ]

                df = pd.concat(
                    [
                        financial_df,
                        non_financial,
                    ],
                    ignore_index=True,
                )

            # --------------------------------------------------
            # Interest Coverage
            # --------------------------------------------------

            elif key == "interest_coverage_min":

                df["interest_coverage"] = (
                    df["interest_coverage"]
                    .replace("Debt Free", float("inf"))
                )

                df = df[
                    (
                        df["interest_coverage"] >= value
                    )
                    |
                    (
                        df["interest_coverage"].isna()
                    )
                ]

            # --------------------------------------------------
            # Asset Turnover
            # --------------------------------------------------

            elif key == "asset_turnover_min":

                df = df[
                    df["asset_turnover"] >= value
                ]

            # --------------------------------------------------
            # Placeholder Metrics
            # --------------------------------------------------

            elif key == "market_cap_min":

                pass

            elif key == "sales_min":

                pass

            elif key == "net_profit_min":

                pass

            elif key == "pe_max":

                pass

            elif key == "pb_max":

                pass

            elif key == "dividend_yield_min":

                pass

            elif key == "dividend_payout_max":

                pass

            else:

                print(f"Unknown filter : {key}")

        df = calculate_quality_score(df)

        df = df.sort_values(
            "composite_quality_score",
            ascending=False,
        )

        return df
            # ==========================================================
    # Run Preset
    # ==========================================================

    def run_preset(self, preset):

        return self.apply_filters(preset)

    # ==========================================================
    # Run Custom Filters
    # ==========================================================

    def run_custom_filter(self, filters):

        df = self.latest_data().copy()

        for key, value in filters.items():

            if key not in df.columns:
                continue

            if isinstance(value, tuple):

                operator, threshold = value

                if operator == ">=":
                    df = df[df[key] >= threshold]

                elif operator == ">":
                    df = df[df[key] > threshold]

                elif operator == "<=":
                    df = df[df[key] <= threshold]

                elif operator == "<":
                    df = df[df[key] < threshold]

                elif operator == "==":
                    df = df[df[key] == threshold]

        df = calculate_quality_score(df)

        df = df.sort_values(
            "composite_quality_score",
            ascending=False,
        )

        return df

    # ==========================================================
    # Available Presets
    # ==========================================================

    def available_presets(self):

        return list(self.config.keys())

    # ==========================================================
    # Latest Dataset
    # ==========================================================

    def latest(self):

        return self.latest_data()
            # ==========================================================
    # Close Connection
    # ==========================================================

    def close(self):

        self.conn.close()


# ==========================================================
# Demo
# ==========================================================

if __name__ == "__main__":

    engine = ScreenerEngine()

    print("=" * 70)
    print("AVAILABLE PRESETS")
    print("=" * 70)

    for preset in engine.available_presets():

        print(f"• {preset}")

    for preset in engine.available_presets():

        print("\n" + "=" * 70)
        print(preset.upper())
        print("=" * 70)

        result = engine.run_preset(preset)

        print(f"Companies Returned : {len(result)}")

        cols = [

            "company_id",
            "company_name",
            "peer_group_name",

            "return_on_equity_pct",
            "return_on_capital_employed_pct",

            "net_profit_margin_pct",

            "debt_to_equity",

            "revenue_cagr_5yr",
            "pat_cagr_5yr",

            "free_cash_flow",

            "composite_quality_score",

        ]

        cols = [
            c
            for c in cols
            if c in result.columns
        ]

        print(result[cols].head(10))

    engine.close()

    print("\n" + "=" * 70)
    print("SCREENER ENGINE READY")
    print("=" * 70)