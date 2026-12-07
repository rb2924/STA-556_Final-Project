# STA 556 Final Project — Medical Insurance Charges

This project examines how smoking status, age, BMI and other individual characteristics are associated with medical insurance charges. It uses descriptive and exploratory analysis, NumPy least squares and bootstrap estimation.

## Data

The dataset, `data/raw/insurance.csv`, contains 1,338 records and seven variables. The intended source is the [Medical Cost Personal Dataset](https://www.kaggle.com/datasets/mirichoi0218/insurance).

The original dataset is preserved, and the cleaned dataset is saved separately in `data/processed/`.

## Running the Project

### 1. Install dependencies

From the repository root, install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

The project was tested using Python 3.13.

### 2. Run the analysis

Open and run the three notebooks in the following order:

1. `notebooks/01_data_cleaning.ipynb`
2. `notebooks/02_exploratory_analysis.ipynb`
3. `notebooks/03_statistical_analysis.ipynb`

Alternatively, run all three notebooks from the terminal:

```bash
python run_analysis.py
```

The notebooks generate the cleaned dataset, statistical tables and figures used in the final report.

### 3. Render the Quarto report

Ensure that [Quarto](https://quarto.org/docs/get-started/) is installed in your working environment.

Check the installation:

```bash
quarto --version
quarto check jupyter
```

From the repository root, render the report:

```bash
quarto render report/insurance_report.qmd
```

The rendered report is saved as `report/insurance_report.html`.

### 4. View the report in GitHub Codespaces

Start a local Python server from the repository root:

```bash
python -m http.server 8000 --bind 0.0.0.0
```

- Open the **Ports** tab in Codespaces.
- Open port `8000` in the browser.
- Navigate to `report/insurance_report.html`.

Keep the port private and the server running while viewing the report. Press `Ctrl+C` to stop the server when finished.

The HTML report can also be opened directly in a browser after downloading it.

If the data or analysis code changes, rerun the notebooks before rendering the report and review the written interpretations.

## Project Structure

| Path | Purpose |
|---|---|
| `data/raw/` | Original dataset |
| `data/processed/` | Cleaned dataset |
| `notebooks/01_data_cleaning.ipynb` | Data inspection, cleaning and feature creation |
| `notebooks/02_exploratory_analysis.ipynb` | Descriptive statistics and visualization |
| `notebooks/03_statistical_analysis.ipynb` | Least squares and bootstrap estimation |
| `src/` | Reusable Python functions |
| `outputs/` | Statistical result tables |
| `figures/` | Saved figures |
| `report/insurance_report.qmd` | Quarto report source |
| `report/insurance_report.html` | Final rendered report |
| `_quarto.yml` | Quarto project configuration |
| `run_analysis.py` | Script for running all notebooks |
| `requirements.txt` | Required Python packages |
| `.gitignore` | Files excluded from version control |

## Limitations

The sampling process and period covered by the medical charges are not documented. The results describe associations rather than causal effects.

One repeated record was retained because individual identifiers were unavailable. Bootstrap confidence intervals assume independent observations and do not account for potential selection bias.