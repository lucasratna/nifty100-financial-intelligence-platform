import pandas as pd
import os

folder = "data/raw"

for file in os.listdir(folder):

    if file.endswith(".xlsx"):

        print("=" * 80)
        print(file)

        df = pd.read_excel(
            os.path.join(folder, file),
            header=None
        )

        print(df.head(10))
        print()