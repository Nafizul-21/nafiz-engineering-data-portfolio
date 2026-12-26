# Phase 1 findings — dataset profile and exploratory analysis

## Scope and reproducibility

This report summarises the Appliances Energy Prediction source CSV by Luis Candanedo, retrieved from the UCI Machine Learning Repository. The accompanying notebook reproduces the data checks and exploratory calculations. Run the notebook before using these findings in a presentation or application.

## Dataset integrity

| Check | Result |
|---|---:|
| Observations | 19,735 |
| Columns | 29 |
| Missing cells in source CSV | 0 |
| Duplicate rows in source CSV | 0 |
| Source timestamps chronological | Yes |
| First timestamp | 2016-01-11 17:00 |
| Last timestamp | 2016-05-27 18:00 |

The 29 columns comprise the timestamp, 27 measured explanatory variables and the target variable `Appliances`.

## Target variable: `Appliances`

| Statistic | Value |
|---|---:|
| Mean | 97.69 Wh per ten-minute interval |
| Median | 60 Wh per ten-minute interval |
| Population standard deviation | 102.52 Wh per ten-minute interval |
| Minimum | 10 Wh |
| 95th percentile | 330 Wh |
| Maximum | 1,080 Wh per ten-minute interval |

The mean is higher than the median, and the maximum is much higher than the median. This suggests a right-skewed distribution with some high-use intervals. The notebook includes a histogram so the distribution can be inspected visually.

## Hour-of-day pattern

The highest mean appliance energy use is at 18:00 (190.36 Wh), and the lowest is at 03:00 (48.24 Wh). This is a descriptive pattern in the observed house; it does not show that the hour itself causes higher consumption.

![Average appliance energy use by hour](../figures/average_energy_by_hour.svg)

[Hourly averages (CSV)](../data/processed/average_energy_by_hour.csv)

## Correlations with appliance energy use

The largest absolute Pearson correlations among the measured predictor variables are:

| Variable | Correlation with `Appliances` |
|---|---:|
| `lights` | 0.1973 |
| `RH_out` | -0.1523 |
| `T2` | 0.1201 |
| `T6` | 0.1176 |
| `T_out` | 0.0992 |

These are modest linear associations. Correlation does not imply causation. Pairwise correlation also cannot rule out non-linear or interacting relationships.

## Interpretation and cautions

- The morning and evening increases may reflect household routines, but the dataset does not identify activities or prove why consumption changes.
- The correlation values are small; no single measured variable has a strong linear relationship with appliance energy use in this dataset.
- Measurements are recorded every ten minutes, so adjacent observations are related.
- The dataset covers one home in Belgium and approximately 4.5 months. It should not be treated as representative of all homes.

## Next step

A later phase can test whether carefully engineered time and environmental features improve prediction. It should use a chronological train/test split to avoid leakage from randomly mixing adjacent observations. No prediction model or accuracy claim is included in Phase 1.

## Source

Candanedo, L. (2017). *Appliances Energy Prediction*. UCI Machine Learning Repository. https://doi.org/10.24432/C5VC8G. Licence: CC BY 4.0.
