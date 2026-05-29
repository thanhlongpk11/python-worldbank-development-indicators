from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_FILE = PROJECT_ROOT / "data" / "raw" / "worldbank_raw.csv"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

CLEAN_OUTPUT_FILE = PROCESSED_DIR / "worldbank_clean_long.csv"
QUALITY_REPORT_FILE = PROCESSED_DIR / "data_quality_report.xlsx"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def read_worldbank_csv(file_path: Path) -> pd.DataFrame:
    """
    Read World Bank CSV export.

    The first 4 rows contain metadata, so the actual table starts on row 5.
    """
    df = pd.read_csv(
        file_path,
        skiprows=4,
        encoding="utf-8-sig"
    )

    return df


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove empty unnamed columns and standardize key column names.
    """
    df = df.copy()

    # Remove extra empty columns such as "Unnamed: 70"
    df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

    rename_map = {
        "Country Name": "country_name",
        "Country Code": "country_code",
        "Indicator Name": "indicator_name",
        "Indicator Code": "indicator_code",
    }

    df = df.rename(columns=rename_map)

    return df


def reshape_to_long_format(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert World Bank data from wide format to long format.

    Wide format:
    country | indicator | 2000 | 2001 | 2002

    Long format:
    country | indicator | year | value
    """
    id_columns = [
        "country_name",
        "country_code",
        "indicator_name",
        "indicator_code",
    ]

    year_columns = [
        col for col in df.columns
        if str(col).isdigit()
    ]

    df_long = df.melt(
        id_vars=id_columns,
        value_vars=year_columns,
        var_name="year",
        value_name="value"
    )

    df_long["year"] = df_long["year"].astype(int)
    df_long["value"] = pd.to_numeric(df_long["value"], errors="coerce")

    df_long = df_long.sort_values(
        by=["country_name", "indicator_name", "year"]
    ).reset_index(drop=True)

    return df_long


def create_quality_report(df_long: pd.DataFrame) -> None:
    """
    Create a simple Excel data quality report.
    """
    summary = {
        "rows": len(df_long),
        "countries": df_long["country_name"].nunique(),
        "indicators": df_long["indicator_name"].nunique(),
        "min_year": df_long["year"].min(),
        "max_year": df_long["year"].max(),
        "available_values": df_long["value"].notna().sum(),
        "missing_values": df_long["value"].isna().sum(),
        "data_availability_rate": df_long["value"].notna().mean(),
    }

    summary_df = pd.DataFrame(
        list(summary.items()),
        columns=["metric", "value"]
    )

    country_availability = (
        df_long
        .groupby(["country_code", "country_name"], as_index=False)
        .agg(
            total_records=("value", "size"),
            available_values=("value", lambda x: x.notna().sum()),
            missing_values=("value", lambda x: x.isna().sum())
        )
    )

    country_availability["availability_rate"] = (
        country_availability["available_values"]
        / country_availability["total_records"]
    )

    indicator_availability = (
        df_long
        .groupby(["indicator_code", "indicator_name"], as_index=False)
        .agg(
            total_records=("value", "size"),
            available_values=("value", lambda x: x.notna().sum()),
            missing_values=("value", lambda x: x.isna().sum())
        )
    )

    indicator_availability["availability_rate"] = (
        indicator_availability["available_values"]
        / indicator_availability["total_records"]
    )

    yearly_availability = (
        df_long
        .groupby("year", as_index=False)
        .agg(
            total_records=("value", "size"),
            available_values=("value", lambda x: x.notna().sum()),
            missing_values=("value", lambda x: x.isna().sum())
        )
    )

    yearly_availability["availability_rate"] = (
        yearly_availability["available_values"]
        / yearly_availability["total_records"]
    )

    with pd.ExcelWriter(QUALITY_REPORT_FILE, engine="openpyxl") as writer:
        summary_df.to_excel(writer, sheet_name="summary", index=False)
        country_availability.to_excel(writer, sheet_name="country_availability", index=False)
        indicator_availability.to_excel(writer, sheet_name="indicator_availability", index=False)
        yearly_availability.to_excel(writer, sheet_name="yearly_availability", index=False)


def main():
    if not RAW_FILE.exists():
        raise FileNotFoundError(
            f"File not found: {RAW_FILE}\n"
            "Please place your CSV file in data/raw/worldbank_raw.csv"
        )

    raw_df = read_worldbank_csv(RAW_FILE)
    cleaned_df = clean_column_names(raw_df)
    long_df = reshape_to_long_format(cleaned_df)

    long_df.to_csv(CLEAN_OUTPUT_FILE, index=False)
    create_quality_report(long_df)

    print("\nCleaning complete.")
    print(f"Clean long-format dataset saved to: {CLEAN_OUTPUT_FILE}")
    print(f"Data quality report saved to: {QUALITY_REPORT_FILE}")

    print("\nPreview:")
    print(long_df.head(10))

    print("\nSummary:")
    print(f"Rows: {len(long_df):,}")
    print(f"Countries: {long_df['country_name'].nunique():,}")
    print(f"Indicators: {long_df['indicator_name'].nunique():,}")
    print(f"Years: {long_df['year'].min()} - {long_df['year'].max()}")
    print(f"Available values: {long_df['value'].notna().sum():,}")
    print(f"Missing values: {long_df['value'].isna().sum():,}")


if __name__ == "__main__":
    main()