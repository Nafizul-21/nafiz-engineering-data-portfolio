# CV project entry — draft for use after your own review

## Household Energy Consumption Analysis and Short-Horizon Prediction
**Guided independent learning project | Python, Pandas, scikit-learn, Matplotlib**

*Phase 1 exploratory analysis and Phase 2 rolling one-step-ahead Ridge regression evaluation prepared. Personal rerun and review pending.*

Suggested bullets to use only after you have rerun the notebook and can explain the work:
- Analysed a public household energy dataset containing 19,735 observations.
- Checked dataset structure, missing values, descriptive statistics and time-of-day consumption patterns.
- Engineered lagged sensor, calendar and previous-consumption features for a ten-minute-ahead rolling prediction task.
- Evaluated a Ridge regression model using a chronological train/validation/test split and compared MAE, RMSE and R² against persistence and training-mean baselines.

Be prepared to explain why the model reduced RMSE but did not improve MAE versus the persistence baseline. Do not claim production deployment or generalisation to other homes.