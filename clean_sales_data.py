"""Load and clean sales_data.csv."""

from pathlib import Path

import pandas as pd

INPUT_PATH = Path(__file__).parent / "archive (1)" / "sales_data.csv"
OUTPUT_PATH = Path(__file__).parent / "archive (1)" / "sales_data_cleaned.csv"


def load_sales_data(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    before = len(df)
    df = df.drop_duplicates()
    df = df.drop_duplicates(subset=["order_id"], keep="first")
    print(f"Removed {before - len(df)} duplicate row(s)")
    return df.reset_index(drop=True)


def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    df = df.replace(r"^\s*$", pd.NA, regex=True)
    df = df.replace(["NA", "N/A", "n/a", "null", "NULL", "None", "none", "nan"], pd.NA)

    text_cols = ["order_name", "quality", "customer_name", "city"]
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].astype("string").str.strip()
            df[col] = df[col].replace("", pd.NA)

    before = len(df)
    df = df.dropna(subset=["order_id", "order_name", "customer_name"])
    if before - len(df):
        print(f"Dropped {before - len(df)} row(s) with missing required fields")

    df["quality"] = df["quality"].fillna("Unknown")
    df["city"] = df["city"].fillna("Unknown")
    return df


def standardize_names(df: pd.DataFrame) -> pd.DataFrame:
    df["order_name"] = df["order_name"].str.strip()
    df["customer_name"] = df["customer_name"].str.strip().str.title()
    df["city"] = df["city"].str.strip().str.title()
    df["quality"] = df["quality"].str.strip().str.title()
    return df


def add_order_date(df: pd.DataFrame) -> pd.DataFrame:
    date_str = df["order_id"].str.extract(r"ORD-(\d{8})-", expand=False)
    df["order_date"] = pd.to_datetime(date_str, format="%Y%m%d", errors="coerce")
    invalid = df["order_date"].isna().sum()
    if invalid:
        print(f"Warning: {invalid} row(s) have invalid order_date")
        df = df.dropna(subset=["order_date"])
    return df


def clean_sales_data(df: pd.DataFrame) -> pd.DataFrame:
    df = remove_duplicates(df)
    df = handle_missing_values(df)
    df = standardize_names(df)
    df = add_order_date(df)
    cols = ["order_id", "order_date", "order_name", "quality", "customer_name", "city"]
    return df[cols]


def main() -> None:
    df = load_sales_data(INPUT_PATH)
    print(f"Loaded {len(df)} rows from {INPUT_PATH.name}")
    cleaned = clean_sales_data(df)
    cleaned.to_csv(OUTPUT_PATH, index=False)
    print(f"Saved {len(cleaned)} rows to {OUTPUT_PATH.name}")
    print(cleaned.dtypes)
    print(cleaned.head())


if __name__ == "__main__":
    main()
