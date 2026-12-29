"""
Data Cleaning Script for CustomerIQ (UCI Online Retail II Dataset)

Reads both worksheets from data/raw/online_retail_II.xlsx without modifying
the raw file, combines them with a Source_Year column, optimizes memory usage,
and exports:
  - data/processed/cleaned_sales.csv
  - data/processed/returns.csv
"""

import gc
from pathlib import Path
import sys

import pandas as pd


def optimize_dataframe_memory(df: pd.DataFrame) -> pd.DataFrame:
    """Reduce DataFrame memory usage using compact, safe data types."""
    # Convert low-cardinality text columns to 'category' to save RAM
    for col in ("Country", "Source_Year"):
        if col in df.columns:
            df[col] = df[col].astype("category")

    # Keep IDs and text codes as pandas nullable string dtype
    for col in ("Invoice", "StockCode", "Description"):
        if col in df.columns:
            df[col] = df[col].astype("string").str.strip()

    # Ensure numeric columns use memory-friendly types without losing precision
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce").astype("Int32")
    df["Price"] = pd.to_numeric(df["Price"], errors="coerce").astype("float64")
    df["Customer ID"] = pd.to_numeric(df["Customer ID"], errors="coerce").astype("Int32")

    # Ensure InvoiceDate is parsed as datetime
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")

    return df


def load_raw_worksheets(raw_file_path: Path) -> pd.DataFrame:
    """Read all worksheets from the raw Excel workbook and combine them."""
    if not raw_file_path.exists():
        raise FileNotFoundError(
            f"Raw dataset not found at: {raw_file_path}\n"
            "Please place 'online_retail_II.xlsx' inside 'data/raw/'."
        )

    sheet_frames = []
    text_dtypes = {
        "Invoice": "string",
        "StockCode": "string",
        "Description": "string",
        "Country": "string",
    }

    print(f"Reading Excel workbook: {raw_file_path}")
    with pd.ExcelFile(raw_file_path, engine="openpyxl") as excel_file:
        if not excel_file.sheet_names:
            raise ValueError("The Excel workbook contains no worksheets.")

        for sheet_name in excel_file.sheet_names:
            print(f"  Loading worksheet: '{sheet_name}'...")
            sheet_df = pd.read_excel(
                excel_file,
                sheet_name=sheet_name,
                dtype=text_dtypes,
            )
            # Track which worksheet each transaction originally came from
            sheet_df["Source_Year"] = sheet_name
            sheet_df = optimize_dataframe_memory(sheet_df)
            sheet_frames.append(sheet_df)

    # Combine all worksheets into a single DataFrame and free temporary memory
    combined_df = pd.concat(sheet_frames, ignore_index=True)
    # Re-apply category dtype after concat so categories are unified
    combined_df["Country"] = combined_df["Country"].astype("category")
    combined_df["Source_Year"] = combined_df["Source_Year"].astype("category")

    del sheet_frames
    gc.collect()
    return combined_df


def clean_and_split_data(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Split combined data into completed sales and negative-quantity returns."""
    # Identify cancellation invoices (Invoice starts with 'C' or 'c')
    is_cancellation = df["Invoice"].str.upper().str.startswith("C", na=False)

    # Completed sales: non-cancellation invoices with strictly positive Quantity and Price
    # Records with missing Customer ID are intentionally kept for product/country analysis
    cleaned_sales_mask = (
        (~is_cancellation)
        & (df["Quantity"] > 0)
        & (df["Price"] > 0)
    )
    cleaned_sales = df.loc[cleaned_sales_mask].copy()

    # Returns: records with negative Quantity retained separately for return analysis
    returns_mask = df["Quantity"] < 0
    returns_df = df.loc[returns_mask].copy()

    return cleaned_sales, returns_df


def main() -> int:
    # Resolve paths relative to the project root (one level up from src/)
    project_root = Path(__file__).resolve().parent.parent
    raw_file_path = project_root / "data" / "raw" / "online_retail_II.xlsx"
    processed_dir = project_root / "data" / "processed"
    cleaned_sales_path = processed_dir / "cleaned_sales.csv"
    returns_path = processed_dir / "returns.csv"

    try:
        # 1-3. Load and combine both worksheets with Source_Year column
        combined_df = load_raw_worksheets(raw_file_path)
        original_total_rows = len(combined_df)

        # 5-6. Split into cleaned sales and returns (keeping missing Customer IDs)
        cleaned_sales, returns_df = clean_and_split_data(combined_df)

        # Free combined DataFrame memory before writing CSV outputs
        del combined_df
        gc.collect()

        # Ensure output directory exists and export processed CSV files
        processed_dir.mkdir(parents=True, exist_ok=True)
        print(f"Saving cleaned sales to: {cleaned_sales_path}")
        cleaned_sales.to_csv(cleaned_sales_path, index=False)

        print(f"Saving returns data to: {returns_path}")
        returns_df.to_csv(returns_path, index=False)

        # 7. Calculate and print summary statistics
        cleaned_sales_rows = len(cleaned_sales)
        returns_rows = len(returns_df)
        missing_customer_id_count = int(cleaned_sales["Customer ID"].isna().sum())
        unique_customers = int(cleaned_sales["Customer ID"].nunique(dropna=True))
        total_revenue = float(
            (cleaned_sales["Quantity"].astype("float64") * cleaned_sales["Price"]).sum()
        )

        print("\n--- Data Cleaning Summary ---")
        print(f"Original total rows               : {original_total_rows:,}")
        print(f"Cleaned sales rows                : {cleaned_sales_rows:,}")
        print(f"Returns rows                      : {returns_rows:,}")
        print(f"Missing Customer ID (cleaned)     : {missing_customer_id_count:,}")
        print(f"Unique customers (cleaned sales)  : {unique_customers:,}")
        print(f"Total revenue (cleaned sales)     : {total_revenue:,.2f}")
        print("-----------------------------")
        return 0

    except FileNotFoundError as exc:
        print(f"[Error] {exc}", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(f"[Data Error] {exc}", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"[Unexpected Error] {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())