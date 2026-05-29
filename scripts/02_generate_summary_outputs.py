from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parents[1]

CLEAN_FILE = PROJECT_ROOT / "data" / "processed" / "worldbank_clean_long.csv"

TABLES_DIR = PROJECT_ROOT / "outputs" / "tables"
CHARTS_DIR = PROJECT_ROOT / "outputs" / "charts"

TABLES_DIR.mkdir(parents=True, exist_ok=True)
CHARTS_DIR.mkdir(parents=True, exist_ok=True)


def load_clean_data() -> pd.DataFrame:
    if not CLEAN_FILE.exists():
        raise FileNotFoundError(
            f"Clean file not found: {CLEAN_FILE}\n"
            "Run scripts\\01_clean_worldbank_data.py first."
        )

    return pd.read_csv(CLEAN_FILE)


def create_latest_year_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Get the latest available value for each country and indicator.
    """
    available = df.dropna(subset=["value"]).copy()

    latest = (
        available
        .sort_values(["country_name", "indicator_name", "year"])
        .groupby(["country_code", "country_name", "indicator_code", "indicator_name"], as_index=False)
        .tail(1)
        .reset_index(drop=True)
    )

    latest = latest.rename(
        columns={
            "year": "latest_available_year",
            "value": "latest_available_value"
        }
    )

    return latest


def create_country_ranking(latest_df: pd.DataFrame) -> pd.DataFrame:
    """
    Rank countries by the latest available indicator value.
    """
    ranking = latest_df.copy()

    ranking["rank_descending"] = (
        ranking["latest_available_value"]
        .rank(method="dense", ascending=False)
        .astype(int)
    )

    ranking = ranking.sort_values("rank_descending")

    return ranking


def create_yearly_global_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate yearly average value across all countries.
    """
    yearly = (
        df
        .dropna(subset=["value"])
        .groupby(["indicator_code", "indicator_name", "year"], as_index=False)
        .agg(
            average_value=("value", "mean"),
            median_value=("value", "median"),
            countries_with_data=("country_name", "nunique")
        )
    )

    return yearly


def export_tables(latest_df, ranking_df, yearly_df):
    excel_output = TABLES_DIR / "worldbank_summary_outputs.xlsx"

    latest_df.to_csv(TABLES_DIR / "latest_available_values.csv", index=False)
    ranking_df.to_csv(TABLES_DIR / "country_ranking_latest_year.csv", index=False)
    yearly_df.to_csv(TABLES_DIR / "yearly_global_summary.csv", index=False)

    with pd.ExcelWriter(excel_output, engine="openpyxl") as writer:
        latest_df.to_excel(writer, sheet_name="latest_values", index=False)
        ranking_df.to_excel(writer, sheet_name="country_ranking", index=False)
        yearly_df.to_excel(writer, sheet_name="yearly_summary", index=False)

    print(f"Summary tables saved to: {TABLES_DIR}")


def create_top_20_chart(ranking_df: pd.DataFrame):
    """
    Create a bar chart for the top 20 countries/entities.
    """
    top_20 = ranking_df.head(20).copy()

    plt.figure(figsize=(12, 8))
    plt.barh(top_20["country_name"], top_20["latest_available_value"])
    plt.gca().invert_yaxis()

    indicator_name = top_20["indicator_name"].iloc[0]
    year = top_20["latest_available_year"].iloc[0]

    plt.title(f"Top 20: {indicator_name} ({year})")
    plt.xlabel("Latest available value")
    plt.ylabel("Country / Economy")
    plt.tight_layout()

    output_path = CHARTS_DIR / "top_20_countries_latest_value.png"
    plt.savefig(output_path, dpi=300)
    plt.close()

    print(f"Chart saved to: {output_path}")


def create_trend_chart(yearly_df: pd.DataFrame):
    """
    Create a trend chart of the global average over time.
    """
    plt.figure(figsize=(12, 6))
    plt.plot(yearly_df["year"], yearly_df["average_value"], marker="o")

    indicator_name = yearly_df["indicator_name"].iloc[0]

    plt.title(f"Average Trend Over Time: {indicator_name}")
    plt.xlabel("Year")
    plt.ylabel("Average value")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    output_path = CHARTS_DIR / "average_trend_over_time.png"
    plt.savefig(output_path, dpi=300)
    plt.close()

    print(f"Chart saved to: {output_path}")


def main():
    df = load_clean_data()

    latest_df = create_latest_year_summary(df)
    ranking_df = create_country_ranking(latest_df)
    yearly_df = create_yearly_global_summary(df)

    export_tables(latest_df, ranking_df, yearly_df)

    create_top_20_chart(ranking_df)
    create_trend_chart(yearly_df)

    print("\nSummary output generation complete.")
    print(f"Latest values: {len(latest_df):,} rows")
    print(f"Ranking rows: {len(ranking_df):,} rows")
    print(f"Yearly summary rows: {len(yearly_df):,} rows")


if __name__ == "__main__":
    main()