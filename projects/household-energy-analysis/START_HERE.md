# Start here — run your energy data project

This is a guided beginner project. You do not need to install Python on your computer to complete it.

## Open the notebook in Google Colab

1. [Open the project notebook in Google Colab](https://colab.research.google.com/github/Nafizul-21/nafiz-engineering-data-portfolio/blob/main/projects/household-energy-analysis/notebooks/energy_analysis.ipynb).
2. Sign in if Colab asks.
3. Choose **Runtime → Run all**.
4. The first cell installs the required packages.
5. The notebook downloads the public UCI dataset, checks it, creates charts and runs the Phase 2 model evaluation.

## What the notebook does

**Phase 1 — exploratory analysis**
- Checks the dataset dimensions, missing values, duplicate rows and timestamps.
- Summarises appliance energy use.
- Explores usage by hour.
- Examines correlations with sensor measurements.

**Phase 2 — one-step-ahead prediction**
- Uses only previous-interval sensor readings and previous appliance consumption to estimate the next ten-minute interval.
- Splits observations chronologically into fitting, validation and final test periods.
- Selects a Ridge regression regularisation value using validation data.
- Compares Ridge with two simple baselines.
- Reports MAE, RMSE and R².

## How to interpret the model

The model's results are mixed, and that is okay:
- Ridge has a lower RMSE than the previous-reading baseline.
- Ridge has a slightly higher MAE than that baseline.
- This means it reduces some large errors but is not best on every metric.

Do not describe this as a production-ready energy forecasting system. It is a learning project using measurements from one home in Belgium.

## Output files

The notebook creates an `outputs/` folder containing:
- Phase 1 hourly averages and chart.
- Phase 2 validation results and model metrics.
- A preview of test predictions.
- A comparison plot and an actual-versus-predicted plot.

In Colab, use the Files panel on the left to inspect or download them.

## Before adding this to your CV

Please:
- Run all notebook cells yourself.
- Read the dataset description, data dictionary and both findings reports.
- Understand a mean, median, correlation, train/validation/test split, MAE, RMSE and R².
- Be able to explain why the model improves RMSE but not MAE versus persistence.
- State clearly that the dataset covers one home and that generalisation has not been tested.

The goal is to build skills and produce work you can confidently explain in an interview.
