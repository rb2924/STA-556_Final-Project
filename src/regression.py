import numpy as np
import pandas as pd

def create_design_matrix(data: pd.DataFrame, model: int, bmi_center: float) -> tuple[np.ndarray, list[str]]:
    """Construct the design matrix and coefficient labels."""
    columns = [np.ones(len(data)), data['smoker_numeric']]
    names = ['Intercept','Smoker']
    if model in [2,3]:
        columns.extend([data['age'], data['bmi']-bmi_center, data['children']])
        names.extend(['Age','BMI (centered)','Children'])
    if model == 3:
        columns.append((data['bmi']-bmi_center)*data['smoker_numeric'])
        names.append('BMI x Smoker')
    return np.column_stack(columns), names

def fit_least_squares(X: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, int, np.ndarray]:
    """Fit least squares using NumPy."""
    beta, _, rank, singular = np.linalg.lstsq(X,y,rcond=None)
    return beta, rank, singular

def regression_metrics(X: np.ndarray, y: np.ndarray, beta: np.ndarray) -> dict:
    """Calculate in-sample fit and matrix diagnostics."""
    y_hat = X @ beta
    errors = y - y_hat
    rss = np.sum(errors ** 2)
    mse = np.mean(errors ** 2)
    rmse = np.sqrt(mse)
    n, p = X.shape
    tss = np.sum((y - y.mean()) ** 2)
    r2 = 1 - rss / tss
    adjusted_r2 = 1 - (1 - r2) * (n - 1) / (n - p)
    rank = np.linalg.matrix_rank(X)
    condition = np.linalg.cond(X)
    return {
        'RSS': rss, 'MSE': mse, 'RMSE': rmse,
        'R2': r2, 'Adjusted R2': adjusted_r2,
        'Rank': rank, 'Columns': p, 'Condition number': condition
    }
