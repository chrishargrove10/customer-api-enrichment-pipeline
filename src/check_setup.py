import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/raw/customers.csv")

def main():
    customers = pd.read_csv(DATA_PATH)

    print("Setup check passed.")
    print(f"Loaded {len(customers)} customer records.")
    print()
    print(customers[["customer_id", "customer_name", "city", "state", "zip"]].head())

if __name__ == "__main__":
    main()
