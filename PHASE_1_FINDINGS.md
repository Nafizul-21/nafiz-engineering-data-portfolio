# Phase 1 findings — dataset profile and first exploration

## Dataset integrity

The complete public CSV was checked: 19,735 observations, 29 columns and 0 empty cells. The observation window runs from 11 January 2016 17:00 to 27 May 2016 18:00.

## Target variable: `Appliances`

| Statistic | Value |
|---|---:|
| Mean | 97.69 Wh |
| Median | 60 Wh |
| Standard deviation (population) | 102.52 Wh |
| Minimum | 10 Wh |
| 95th percentile | 330 Wh |
| Maximum | 1,080 Wh |

The mean is higher than the median, and the maximum is much higher than the median. This indicates a right-skewed distribution with some high-use intervals. The histogram in the notebook will let us inspect that distribution directly.

## Hour-of-day pattern

The largest average appliance use occurs at 18:00 (190.36 Wh); the smallest occurs at 03:00 (48.24 Wh). This is a descriptive pattern in this one-house dataset. It does not show that the hour itself causes greater consumption.

![Average appliance energy use by hour](outputs/average_energy_by_hour.svg)

[Download hourly averages](outputs/average_energy_by_hour.csv)

## Correlations with `Appliances`

The largest absolute Pearson correlations among the supplied predictors are modest: `lights` (0.1973), `RH_out` (-0.1523), `T2` (0.1201), `T6` (0.1176), and `T_out` (0.0992). These are weak linear associations in this dataset. Correlation does not imply causation, and low pairwise correlation does not rule out more complex relationships.

## Cautions

- The observations are time-series measurements at ten-minute intervals, so adjacent observations are related.
- The dataset covers one home in Belgium and about 4.5 months only.
- This is an exploratory baseline, not a validated prediction system.
- Before machine learning, we should build features carefully and use a chronological split.

## Sources

Candanedo, L. (2017). *Appliances Energy Prediction*. UCI Machine Learning Repository. DOI: https://doi.org/10.24432/C5VC8G. Licence: CC BY 4.0.
