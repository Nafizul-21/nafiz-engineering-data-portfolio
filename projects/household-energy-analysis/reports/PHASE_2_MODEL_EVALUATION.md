# Phase 2 — rolling one-step-ahead energy prediction

## Objective

Test whether recent household measurements help estimate appliance energy use at the **next ten-minute observation**. This is a rolling one-step-ahead task, not a long-range forecast.

## Prediction setup

- Dataset: Appliances Energy Prediction by Luis Candanedo (2017), UCI Machine Learning Repository.
- Raw observations: 19,735.
- Usable rows after creating a twelve-observation rolling feature: 19,723.
- Target: appliance energy use at time *t* (Wh per ten-minute interval).
- Sensor and light inputs: values recorded at time *t−1*.
- Calendar features: known hour-of-day and day-of-week encodings for time *t*.
- Consumption history: appliance use at *t−1* and trailing means across the previous 3, 6 and 12 readings.
- The model does not use sensor measurements or appliance use from the target interval itself.
- Chronological split: first 64% for initial model fitting, next 16% for hyperparameter validation, final 20% for an untouched test period. After selecting regularisation strength, the model is refit on the full first 80%.
- Standardisation is fitted only on the training data.

The rolling test evaluates each next interval after the preceding observation becomes available. This assumes a real system receives a new measurement every ten minutes. It is not a one-time forecast of the whole future test period.

## Model and validation

A Ridge regression model was selected as an interpretable, regularised linear model. The regularisation parameter was selected from `[0.1, 1, 10, 30, 100, 300, 1000]` using validation RMSE. The selected value was **30**.

Validation sample sizes:
- Initial fit: 12,622 observations.
- Validation: 3,156 observations.
- Final training period after refitting: 15,778 observations.
- Untouched test period: 3,945 observations.

## Final holdout results

| Model | MAE (Wh) | RMSE (Wh) | R² |
|---|---:|---:|---:|
| Ridge regression | 27.437 | 60.375 | 0.5561 |
| Persistence baseline (previous reading) | 26.591 | 66.353 | 0.4638 |
| Training-mean baseline | 52.534 | 90.636 | -0.0004 |

![Model comparison](../figures/phase_2_model_comparison.svg)

The Ridge model's RMSE is **9.01% lower** than the persistence baseline, and its R² is higher. However, its MAE is **3.18% higher** than persistence. This means Ridge reduces some large errors but is not better on every measure. The simple previous-reading baseline remains difficult to beat for typical absolute error.

## Interpretation

- Recent consumption and sensor conditions provide useful information about the next interval.
- Ridge is more stable against some large deviations, reflected by lower RMSE than persistence.
- Its slightly worse MAE shows why more than one metric should be reported.
- An R² of 0.5561 means substantial variation remains unexplained.

## Limitations

1. The source data represents a single low-energy home in Belgium over about 4.5 months in 2016.
2. The results are specific to this time-ordered split and should not be generalised to other homes.
3. The rolling test assumes the previous ten-minute target reading is available before each new prediction.
4. The model is linear and may underfit sharp appliance-use spikes.
5. The result is a short-horizon estimate, not a long-term energy forecast or deployed system.
6. No external validation on another home or time period has been performed.

## Reproducible outputs

The notebook runs feature engineering, validation, final fit, baseline comparison and plots. It writes:
- `phase_2_model_metrics.csv`
- `ridge_validation_results.csv`
- `holdout_forecast_comparison.png`
- `actual_vs_predicted.png`

Committed reference tables are available in `data/processed/`; the comparison chart is in `figures/`.

## Source

Candanedo, L. (2017). *Appliances Energy Prediction*. UCI Machine Learning Repository. https://doi.org/10.24432/C5VC8G. Licence: CC BY 4.0.
