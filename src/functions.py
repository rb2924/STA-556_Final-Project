import numpy as np


def clean_data(data):
    """Standardize column names and category labels without changing raw data."""
    clean = data.copy()
    clean.columns = clean.columns.str.strip().str.lower()
    for col in ["sex", "smoker", "region"]:
        clean[col] = clean[col].str.strip().str.lower()
    clean = clean.dropna(subset=["charges", "smoker", "age", "bmi"])
    return clean.reset_index(drop=True)


def validate_data(data):
    """Check the variables needed for the analysis."""
    required = ["age", "sex", "bmi", "children", "smoker", "region", "charges"]
    if not set(required).issubset(data.columns):
        raise ValueError("Required columns are missing.")
    if set(data["smoker"].unique()) != {"yes", "no"}:
        raise ValueError("Expected both yes and no smoking groups.")
    numeric = data[["age", "bmi", "charges"]].to_numpy(dtype=float)
    if not np.isfinite(numeric).all():
        raise ValueError("Non-finite numeric values found.")
    if (data["age"] <= 0).any() or (data["bmi"] <= 0).any() or (data["charges"] < 0).any():
        raise ValueError("Invalid age, BMI or charges.")
    if data["smoker"].value_counts().min() < 2:
        raise ValueError("Each group needs at least two observations.")
    return True


def summarize_charges(data, group):
    """Summarize charges within categories of a selected variable."""
    return data.groupby(group)["charges"].agg(["count", "mean", "median", "std", "min", "max"])


def bootstrap_difference(x, y, n_boot, rng):
    """Resample independently within two groups and return mean differences."""
    if n_boot < 2 or len(x) < 2 or len(y) < 2:
        raise ValueError("Need at least two replicates and two values per group.")
    results = np.empty(n_boot)
    for b in range(n_boot):
        x_b = rng.choice(x, size=len(x), replace=True)
        y_b = rng.choice(y, size=len(y), replace=True)
        results[b] = x_b.mean() - y_b.mean()
    return results
