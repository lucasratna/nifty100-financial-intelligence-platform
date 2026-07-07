def __init__(
    self,
    db_path="nifty100.db",
    config_path="config/screener_config.yaml",
):

    self.conn = sqlite3.connect(db_path)

    with open(config_path, "r") as file:
        self.config = yaml.safe_load(file)

    # -----------------------------
    # Financial Ratios
    # -----------------------------
    self.df = pd.read_sql(
        """
        SELECT *
        FROM financial_ratios_final
        """,
        self.conn,
    )

    # -----------------------------
    # Company Scores
    # -----------------------------
    self.company_score = pd.read_sql(
        """
        SELECT *
        FROM company_score
        """,
        self.conn,
    )

    # -----------------------------
    # Company Master
    # -----------------------------
    self.companies = pd.read_sql(
        """
        SELECT *
        FROM companies
        """,
        self.conn,
    )

    # -----------------------------
    # Peer Groups
    # -----------------------------
    self.peer = pd.read_sql(
        """
        SELECT *
        FROM peer_groups
        """,
        self.conn,
    )

    # -----------------------------
    # Merge Company Scores
    # -----------------------------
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

    # -----------------------------
    # Rename overall_score
    # -----------------------------
    self.df.rename(
        columns={
            "overall_score": "composite_quality_score"
        },
        inplace=True,
    )

    # -----------------------------
    # Merge Company Names
    # -----------------------------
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

    self.df.drop(columns=["id"], inplace=True)

    # -----------------------------
    # Merge Peer Groups
    # -----------------------------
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

    return (
        df.sort_values("year")
          .groupby("company_id")
          .tail(1)
          .reset_index(drop=True)
    )    
