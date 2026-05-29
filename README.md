# Python World Bank Development Indicators Pipeline

This repository demonstrates a Python workflow for cleaning, reshaping, validating, analyzing, and reporting on World Bank development indicator data.

The project uses a World Bank World Development Indicators CSV export and turns it into analysis-ready datasets, quality assurance outputs, summary tables, charts, and a short automated report.

## Indicator Analyzed

Government expenditure on education, total (% of GDP)

## Project Purpose

This project shows how Python can be used in international development, monitoring, evaluation, and learning work to:

- clean raw development indicator data
- reshape wide-format data into long format
- assess data availability and missing values
- generate country rankings
- produce trend analysis
- export Excel-ready reporting tables
- create charts for communication and reporting
- generate a short Markdown analysis report

## Project Structure

```text
data/
  raw/              Raw World Bank CSV file
  processed/        Clean long-format dataset and data quality report

scripts/
  00_inspect_worldbank_csv.py
  01_clean_worldbank_data.py
  02_generate_summary_outputs.py
  03_generate_report.py

outputs/
  tables/           CSV and Excel summary outputs
  charts/           PNG charts
  reports/          Markdown analysis report