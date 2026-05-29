# World Bank Development Indicator Analysis Report

## Indicator analyzed

**Indicator name:** Government expenditure on education, total (% of GDP)  
**Indicator code:** SE.XPD.TOTL.GD.ZS

## Dataset overview

- Countries / economies included: 266
- Years covered: 1960 to 2025
- Available data points: 6,341
- Missing data points: 11,215
- Earliest year with data: 1970
- Latest year with data: 2025

## Latest available values

This analysis uses the latest available value for each country or economy, rather than forcing all countries to use the same year. This avoids excluding countries where the most recent year is missing.

## Top 10 countries / economies by latest available value

| country_name          |   year |    value |
|:----------------------|-------:|---------:|
| Kiribati              |   2023 | 16.3905  |
| American Samoa        |   2006 | 14.717   |
| Tuvalu                |   2023 | 12.8457  |
| Micronesia, Fed. Sts. |   2020 | 11.5591  |
| Namibia               |   2024 |  9.08441 |
| Algeria               |   2024 |  8.97772 |
| Cuba                  |   2022 |  8.44086 |
| Solomon Islands       |   2023 |  8.29349 |
| Botswana              |   2020 |  8.05834 |
| Marshall Islands      |   2022 |  7.70088 |

## Bottom 10 countries / economies by latest available value

| country_name       |   year |       value |
|:-------------------|-------:|------------:|
| Somalia, Fed. Rep. |   2023 | 8.14262e-06 |
| Nigeria            |   2023 | 0.319069    |
| Zimbabwe           |   2023 | 0.384771    |
| Papua New Guinea   |   2023 | 0.782123    |
| Haiti              |   2023 | 0.964648    |
| Lebanon            |   2024 | 1.22491     |
| Lao PDR            |   2023 | 1.23375     |
| Indonesia          |   2023 | 1.27517     |
| South Sudan        |   2016 | 1.56539     |
| Cayman Islands     |   2023 | 1.57024     |

## Global trend summary

The yearly global summary calculates the average and median value across countries with available data in each year.

|   year |   average_value |   median_value |   countries_with_data |
|-------:|----------------:|---------------:|----------------------:|
|   2016 |         4.34085 |        4.21428 |                   207 |
|   2017 |         4.21764 |        4.03832 |                   215 |
|   2018 |         4.21013 |        4.07182 |                   210 |
|   2019 |         4.17906 |        4.0189  |                   212 |
|   2020 |         4.52817 |        4.29654 |                   215 |
|   2021 |         4.35973 |        4.11373 |                   211 |
|   2022 |         4.13577 |        3.83975 |                   207 |
|   2023 |         3.8542  |        3.51484 |                   154 |
|   2024 |         4.55436 |        4.13491 |                    42 |
|   2025 |         4.23663 |        4.23663 |                     2 |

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
