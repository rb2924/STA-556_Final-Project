import numpy as np
import pandas as pd

def clean_data(data: pd.DataFrame) -> pd.DataFrame:
    """Standardize text and numeric columns without changing the input."""
    data = data.copy()
    for col in ['sex', 'smoker', 'region']:
        data[col] = data[col].str.strip().str.lower()
    for col in ['age', 'bmi', 'children', 'charges']:
        data[col] = pd.to_numeric(data[col], errors='raise')
    return data

def validate_data(data: pd.DataFrame) -> None:
    """Check required fields, missingness and plausible values."""
    required = ['age','sex','bmi','children','smoker','region','charges']
    if not (set(required).issubset(data.columns)):
        raise ValueError('Required columns missing')
    if not (not data[required].isna().any().any()):
        raise ValueError('Missing values detected')
    if not (np.isfinite(data[['age','bmi','children','charges']]).all().all()):
        raise ValueError('Non-finite numeric values')
    if not (data['age'].between(18, 120).all()):
        raise ValueError('Invalid age')
    if not ((data['bmi'] > 0).all() and (data['charges'] > 0).all()):
        raise ValueError('BMI and charges must be positive')
    if not ((data['children'] >= 0).all()):
        raise ValueError('Negative children count')
    if not ((data['children'] % 1 == 0).all()):
        raise ValueError('Children must be integers')
    if not (data['smoker'].isin(['yes','no']).all()):
        raise ValueError('Invalid smoking status')
    if not (data['sex'].isin(['female','male']).all()):
        raise ValueError('Invalid sex')
    if not (data['region'].isin(['northeast','northwest','southeast','southwest']).all()):
        raise ValueError('Invalid region')

def create_features(data: pd.DataFrame) -> pd.DataFrame:
    """Create variables used in summaries and regression."""
    data = data.copy()
    data['age_group'] = pd.cut(data['age'], [17,29,39,49,59,np.inf], labels=['18-29','30-39','40-49','50-59','60+'])
    data['bmi_group'] = pd.cut(data['bmi'], [0,18.5,25,30,np.inf], labels=['Underweight','Normal','Overweight','Obesity'], right=False)
    data['smoker_numeric'] = data['smoker'].map({'no':0,'yes':1})
    data['log_charges'] = np.log(data['charges'])
    return data

def summarize_charges(data: pd.DataFrame, group: str) -> pd.DataFrame:
    """Summarize charges for each category."""
    grouped = data.groupby(group, observed=True)['charges']
    summary = grouped.agg(['size', 'mean', 'median', 'std'])
    summary = summary.rename(columns={'size': 'count', 'std': 'sd'})
    summary['q1'] = grouped.quantile(0.25)
    summary['q3'] = grouped.quantile(0.75)
    return summary.reset_index()
