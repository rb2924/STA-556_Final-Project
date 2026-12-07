import numpy as np
from .regression import fit_least_squares

def bootstrap_difference(x,y,statistic,n_boot,rng):
    """Resample each group separately and calculate a difference."""
    results = np.empty(n_boot)
    for b in range(n_boot):
        sample_x = rng.choice(x, size=len(x), replace=True)
        sample_y = rng.choice(y, size=len(y), replace=True)
        results[b] = statistic(sample_x) - statistic(sample_y)
    return results

def bootstrap_regression(X,y,n_boot,rng):
    """Resample complete individual rows, preserving predictor-response pairs."""
    results = np.empty((n_boot,X.shape[1]))
    for b in range(n_boot):
        indices = rng.choice(len(y),size=len(y),replace=True)
        beta,rank,_ = fit_least_squares(X[indices],y[indices])
        if rank != X.shape[1]:
            raise ValueError('Rank-deficient bootstrap sample')
        results[b] = beta
    return results

def bootstrap_summary(observed, samples):
    """Return bootstrap estimate, standard error, bias and percentile limits."""
    bootstrap_mean = samples.mean()
    bootstrap_se = samples.std(ddof=1)
    bootstrap_bias = bootstrap_mean - observed
    bootstrap_ci = np.quantile(samples, [0.025, 0.975])
    return {
        'Estimate': observed,
        'Bootstrap mean': bootstrap_mean,
        'Bootstrap SE': bootstrap_se,
        'Bias': bootstrap_bias,
        'Lower 95%': bootstrap_ci[0],
        'Upper 95%': bootstrap_ci[1]
    }
