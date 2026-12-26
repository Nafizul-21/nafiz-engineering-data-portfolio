# Household Energy Consumption Analysis

**Author:** Nafizul Islam Khadem  
**Status:** Phase 1 exploratory analysis and Phase 2 rolling prediction model prepared; personal rerun and review pending.  
**Tools:** Python, Pandas, Matplotlib, Seaborn

## Project question

What patterns appear in household appliance electricity use, and how do indoor/outdoor environmental measurements relate to that use?

## Dataset

This project uses the **Appliances Energy Prediction** dataset by Luis Candanedo (2017), from the UCI Machine Learning Repository. The source CSV has 19,735 observations and 29 columns: a timestamp, 27 measured predictor variables, and the target `Appliances`. Records are at ten-minute intervals from 11 January to 27 May 2016. Appliance energy use is measured in watt-hours (Wh).

- [Official UCI dataset page](https://archive.ics.uci.edu/dataset/374/appliances-energy-prediction)
- DOI: https://doi.org/10.24432/C5VC8G
- Licence: CC BY 4.0. Retain the creator and repository attribution when sharing or adapting the data.

The raw CSV is not included in this repository. The notebook loads it from `data/raw/` when you have used the download script; otherwise, it retrieves the dataset directly from UCI through `ucimlrepo`. The first online download requires an internet connection.

## Phase 1 scope

1. Download and inspect the public dataset.
2. Check dimensions, data types, missing values and duplicate rows.
3. Summarise appliance energy use.
4. Explore average appliance consumption by hour.
5. Calculate Pearson correlations with numerical measurements.
6. Explain what the results can and cannot tell us.
7. Build a rolling one-step-ahead Ridge regression model and compare it with persistence and training-mean baselines.

## Files

- [Notebook](notebooks/energy_analysis.ipynb) — reproducible, step-by-step analysis.
- [Findings](reports/PHASE_1_FINDINGS.md) — summary of the verified source-data profile.
- [Phase 2 model evaluation](reports/PHASE_2_MODEL_EVALUATION.md) — chronological Ridge model and baseline comparison.
- [Phase 2 model evaluation](reports/PHASE_2_MODEL_EVALUATION.md) — chronological Ridge model and baseline comparison.
- [Data dictionary](docs/DATA_DICTIONARY.md) — descriptions of the dataset columns.
- [Hourly chart](figures/average_energy_by_hour.svg) and [hourly summary CSV](data/processed/average_energy_by_hour.csv).
- [Download script](scripts/download_data.py) — optional local copy of the raw CSV.
- [Requirements](requirements.txt) — Python packages used.

## Reproduce the analysis

New to Python or notebooks? Start with the [beginner guide](START_HERE.md).

### Option A — Google Colab
1. [Open the notebook directly in Google Colab](https://colab.research.google.com/github/Nafizul-21/nafiz-engineering-data-portfolio/blob/main/projects/household-energy-analysis/notebooks/energy_analysis.ipynb).
2. Sign in if Colab asks you to, then choose **Runtime → Run all**.
3. The first cell installs the required packages. The notebook then loads the local CSV if present or downloads it from UCI.

### Option B — run locally
From this project folder:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab
```

Open `notebooks/energy_analysis.ipynb` and run all cells. On Windows, activate the environment with `.venv\\Scripts\\activate`.

## Verified source-data profile

| Check | Result |
|---|---:|
| Observations | 19,735 |
| Total columns | 29 |
| Missing cells in source CSV | 0 |
| Duplicate rows in source CSV | 0 |
| Source timestamps chronological | Yes |
| Date range | 2016-01-11 17:00 to 2016-05-27 18:00 |
| Mean appliance use per ten-minute interval | 97.69 Wh |
| Median appliance use per ten-minute interval | 60 Wh |
| Minimum / maximum | 10 / 1,080 Wh |

The hourly averages and correlation values are documented in the findings report. The notebook reproduces the calculations.

## Limitations

- The dataset represents one low-energy house in Belgium over about 4.5 months, not all households or countries.
- These are observational measurements. Correlation does not establish cause and effect.
- The data is time-series data; adjacent ten-minute measurements are not independent.
- Phase 1 is exploratory analysis only. It does not contain a trained or validated prediction model.

## Phase 2 — model evaluation

Phase 2 implements a rolling one-step-ahead Ridge regression model. The first 64% of usable rows are used for initial fitting, the next 16% for alpha selection, and the final 20% for an untouched chronological test. The model is compared with a previous-reading persistence baseline and a training-mean baseline using MAE, RMSE and R². See the [Phase 2 report](reports/PHASE_2_MODEL_EVALUATION.md).

The report includes the measured trade-off: Ridge reduces RMSE versus persistence but has slightly higher MAE. This is reported honestly rather than presenting the model as better on every measure.

**Before describing the project as personal experience, rerun the notebook yourself and make sure you can explain its assumptions and limitations.**
