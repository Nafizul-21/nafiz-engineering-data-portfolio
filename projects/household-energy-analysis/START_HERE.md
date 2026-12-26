# Start here — run your first data project

This is a guided beginner project. You do not need to install Python on your computer to complete the first run.

## Easiest route: Google Colab

1. Open the [Household Energy Analysis notebook in Google Colab](https://colab.research.google.com/github/Nafizul-21/nafiz-engineering-data-portfolio/blob/main/projects/household-energy-analysis/notebooks/energy_analysis.ipynb).
2. Sign in to your Google account if asked.
3. In Colab, choose **Runtime → Run all**.
4. The first cell installs the required packages. Allow it to finish.
5. The notebook then downloads the public UCI dataset, checks it, creates tables and displays charts.
6. Read the Markdown explanation before each code cell. Do not just run the notebook without understanding the output.

## What should you see?

The downloaded source snapshot used for this project contains:
- 19,735 rows and 29 columns.
- 0 missing cells.
- Appliance energy use averaging about 97.69 Wh per ten-minute observation.
- The highest average use by hour around 18:00, about 190.36 Wh.

If your output differs, do not edit the data to force a match. Check that the notebook retrieved the correct dataset version and ask for help interpreting the difference.

## What files does the notebook create?

It creates an `outputs/` folder in the notebook's current working directory, containing:
- `average_energy_by_hour.csv`
- `average_energy_by_hour.png`

In Colab, these files are in the Files panel on the left. To download one, right-click it and choose **Download**.

## Before adding this to your CV

Please:
- run the notebook yourself;
- read the dataset description and data dictionary;
- understand what a mean, median and correlation mean;
- be able to explain why correlation does not prove causation;
- be honest that machine-learning prediction is a future phase, not a completed result.

The objective is to learn and produce work you can confidently explain in an interview.
