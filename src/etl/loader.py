import os
import pandas as pd


class ExcelLoader:

    def __init__(self, data_folder):
        self.data_folder = data_folder

    def list_files(self):
        return [
            file
            for file in os.listdir(self.data_folder)
            if file.endswith((".xlsx", ".xls", ".csv"))
        ]

    def load_file(self, filename):

        filepath = os.path.join(self.data_folder, filename)

        # Files whose headers are already on the first row
        files_with_header_row_0 = [
            "financial_ratios.xlsx",
            "market_cap.xlsx",
            "peer_groups.xlsx",
            "sectors.xlsx",
            "stock_prices.xlsx"
        ]

        if filename.endswith(".csv"):
            return pd.read_csv(filepath)

        if filename in files_with_header_row_0:
            df = pd.read_excel(filepath)
        else:
            # Skip the title row and use the second row as headers
            df = pd.read_excel(filepath, header=1)

        # Clean column names
        df.columns = (
            df.columns.astype(str)
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
        )

        return df

    def load_all(self):

        datasets = {}

        for file in self.list_files():

            df = self.load_file(file)

            datasets[file] = df

            print("\n" + "=" * 60)
            print(f"Loaded: {file}")
            print(f"Rows    : {df.shape[0]}")
            print(f"Columns : {df.shape[1]}")
            print("Column Names:")
            print(df.columns.tolist())

        return datasets


if __name__ == "__main__":

    loader = ExcelLoader("data/raw")

    datasets = loader.load_all()