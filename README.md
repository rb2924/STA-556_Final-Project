# STA 556 Final Project — Medical Insurance Charges

This project examines how smoking status, age, BMI and other characteristics are associated with medical insurance charges. It uses descriptive analysis, NumPy least squares and bootstrap estimation.

## Data

The dataset used in this project is the [Medical Cost Personal Dataset](https://www.kaggle.com/datasets/mirichoi0218/insurance), published on Kaggle by Miri Choi. It contains 1,338 records and seven variables.

The database is distributed under the [Open Database License (ODbL) v1.0](https://opendatacommons.org/licenses/odbl/1-0/), and its contents are licensed under the [Database Contents License (DbCL) v1.0](https://opendatacommons.org/licenses/dbcl/1-0/).

The original dataset is preserved in `data/raw/`, while the cleaned dataset is saved in `data/processed/`. Both datasets are made available under their applicable original licenses.

The dataset is used for educational purposes to demonstrate statistical computing, exploratory data analysis, regression and bootstrap estimation.

## Run the project

From the repository root, using Python 3.13 (the tested version):

```bash
python -m pip install -r requirements.txt
python run_analysis.py
quarto render report/insurance_report.qmd
```

Quarto is installed separately. Alternatively, open and run the notebooks in numerical order using the same Python environment. The notebooks support execution from the root or the notebooks directory. The report reads the saved outputs; rerun the notebooks before rendering after data or code changes. Review narrative interpretations if the data change.

## Structure

| Path | Purpose |
|---|---|
| `data/raw/` | Original data |
| `data/processed/` | Cleaned data |
| `notebooks/01_data_cleaning.ipynb` | Inspection, cleaning, feature creation |
| `notebooks/02_exploratory_analysis.ipynb` | Summaries, reshaping and plots |
| `notebooks/03_statistical_analysis.ipynb` | Least squares and bootstrap |
| `src/` | Reusable functions |
| `outputs/` | Result tables |
| `figures/` | Saved plots |
| `report/insurance_report.qmd` | Quarto report source |

## Limitations

The sampling process and charge period are not documented. Results are associations, not causal effects. One repeated row is retained because individual identifiers are unavailable. Bootstrap intervals assume independent observations and do not correct selection bias.

## Viewing the report in Codespaces

After rendering, run `python -m http.server 8000 --bind 0.0.0.0` from the project root. Open private port 8000 in the Ports tab and navigate to `report/insurance_report.html`. Press Ctrl+C to stop the server.

## Data provenance and additional checks

The dataset is associated with Brett Lantz, *Machine Learning with R* (2013), Chapter 6, which describes simulated medical expenses based on demographic statistics. See the [R dataset documentation](https://search.r-project.org/CRAN/refmans/PPtreeregViz/html/insurance.html). Results are illustrative, not real-world estimates.

Notebook 03 compares bootstrap standard errors with Welch, classical OLS and HC3 standard errors, and fits the same design to log charges as a robustness check. The report uses inline Python expressions for numerical results. Shared paths and figure saving are in `src/config.py`.
