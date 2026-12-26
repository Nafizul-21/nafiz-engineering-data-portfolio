# Household Energy Consumption Analysis

**Author:** Nafizul Islam Khadem  
**Status:** Phase 1 — dataset profiling and exploratory data analysis prepared; next phase is feature engineering and model evaluation.

## Project question

What patterns appear in household appliance electricity use, and how do indoor/outdoor environmental measurements relate to that use?

## Dataset

This project uses the **Appliances Energy Prediction** dataset by Luis Candanedo (2017), hosted by the UCI Machine Learning Repository. It contains 19,735 ten-minute observations from one low-energy house in Belgium, recorded from 11 January to 27 May 2016. The target `Appliances` records appliance energy use in watt-hours (Wh). UCI reports 28 predictor features, one target, and no missing values.

- [Official UCI dataset page](https://archive.ics.uci.edu/dataset/374/appliances-energy-prediction)
- DOI: https://doi.org/10.24432/C5VC8G
- Licence: CC BY 4.0 — credit the dataset creator and UCI when sharing/adapting the data.

The raw CSV is not committed to this repository because it is an 11.4 MB external dataset. The notebook retrieves it through the UCI `ucimlrepo` package when executed.

## Phase 1 work

1. Retrieve the public dataset and inspect its shape and columns.
2. Check data types, missing values and duplicate rows.
3. Summarise the target variable.
4. Explore average appliance consumption by hour.
5. Explore simple correlations as descriptive relationships, not causal effects.

See [`../energy_analysis.ipynb`](../energy_analysis.ipynb) for the reproducible notebook and [`PHASE_1_FINDINGS.md`](PHASE_1_FINDINGS.md) for the dataset profile.

## Verified source-data profile

| Check | Result |
|---|---:|
| Observations | 19,735 |
| Columns | 29 (date + 27 other predictors + target) |
| Missing values | 0 |
| Date range | 2016-01-11 17:00 to 2016-05-27 18:00 |
| Mean appliance use | 97.69 Wh |
| Median appliance use | 60 Wh |
| Minimum / maximum | 10 / 1,080 Wh |

These figures were checked against the public CSV, not estimated from a sample.

## Limitations

- The dataset represents one house and around 4.5 months, not all households or countries.
- Correlation does not establish causation.
- This first phase is exploratory; it does not yet claim a predictive model or real-world forecasting accuracy.
- Later modelling must use a time-aware train/test split to avoid leakage from randomly mixing adjacent time points.

## Next phase

Feature engineering, a chronological baseline split, and a simple regression model will be added only after the exploratory analysis is understood and reviewed.
