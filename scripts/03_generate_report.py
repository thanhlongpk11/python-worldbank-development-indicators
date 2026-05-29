from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]

CLEAN_FILE = PROJECT_ROOT / "data" / "processed" / "worldbank_clean_long.csv"
REPORTS_DIR = PROJECT_ROOT / "outputs" / "reports"

REPORTS_DIR.mkdir(parents=True, exist_ok=True)

REPORT_FILE = REPORTS_DIR / "worldbank_analysis_report.md"


def main():
    df = pd.read_csv(CLEAN_FILE)

    indicator_name = df["indicator_name"].dropna().iloc[0]
    indicator_code = df["indicator_code"].dropna().iloc[0]

    available = df.dropna(subset=["value"]).copy()

    latest = (
        available
        .sort_values(["country_name", "year"])
        .groupby(["country_code", "country_name"], as_index=False)
        .tail(1)
        .reset_index(drop=True)
    )

    top_10 = latest.sort_values("value", ascending=False).head(10)
    bottom_10 = latest.sort_values("value", ascending=True).head(10)

    latest_year = available["year"].max()
    earliest_year = available["year"].min()

    yearly_summary = (
        available
        .groupby("year", as_index=False)
        .agg(
            average_value=("value", "mean"),
            median_value=("value", "median"),
            countries_with_data=("country_name", "nunique")
        )
    )

    report = f"""# World Bank Development Indicator Analysis Report

## Indicator analyzed

**Indicator name:** {indicator_name}  
**Indicator code:** {indicator_code}

## Dataset overview

- Countries / economies included: {df["country_name"].nunique():,}
- Years covered: {df["year"].min()} to {df["year"].max()}
- Available data points: {available.shape[0]:,}
- Missing data points: {df["value"].isna().sum():,}
- Earliest year with data: {earliest_year}
- Latest year with data: {latest_year}

## Latest available values

This analysis uses the latest available value for each country or economy, rather than forcing all countries to use the same year. This avoids excluding countries where the most recent year is missing.

## Top 10 countries / economies by latest available value

{top_10[["country_name", "year", "value"]].to_markdown(index=False)}

## Bottom 10 countries / economies by latest available value

{bottom_10[["country_name", "year", "value"]].to_markdown(index=False)}

## Global trend summary

The yearly global summary calculates the average and median value across countries with available data in each year.

{yearly_summary.tail(10).to_markdown(index=False)}

## Methodological notes

- The original World Bank CSV was downloaded in wide format.
- Python was used to reshape the data into long format.
- Missing values were preserved as blank values and converted to null values.
- The analysis uses available country-year observations only.
- Regional aggregates and country-level economies are both retained unless filtered separately.

## Outputs generated

- Clean long-format dataset
- Data quality report
- Latest available value table
- Country ranking table
- Yearly summary table
- Top 20 chart
- Average trend chart
"""

    REPORT_FILE.write_text(report, encoding="utf-8")

    print(f"Report generated: {REPORT_FILE}")


if __name__ == "__main__":
    main()