import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def column_stats(series):
    """Summary statistics for one column. Numeric and text columns get different stats."""
    stats = {
        "count": int(series.count()),  # non-missing values
        "missing": int(series.isna().sum()),
        "missing %": round(series.isna().mean() * 100, 2) if len(series) > 0 else 0.0,
    }
    if pd.api.types.is_numeric_dtype(series):
        stats["mean"] = round(series.mean(), 2)
        stats["median"] = round(series.median(), 2)
        stats["std"] = round(series.std(), 2)
        stats["min"] = series.min()
        stats["max"] = series.max()
    else:
        stats["unique"] = int(series.nunique())
        top = series.mode()
        stats["most common"] = top.iloc[0] if len(top) > 0 else None
    return stats


def compare_distributions(history, column, v1, v2):
    """Return a side-by-side table of a column's stats in two versions."""
    df1 = history.get_version(v1)
    df2 = history.get_version(v2)
    if column not in df1.columns or column not in df2.columns:
        raise ValueError(f"Column '{column}' is not in both versions")

    table = pd.DataFrame({
        f"v{v1}": column_stats(df1[column]),
        f"v{v2}": column_stats(df2[column]),
    })
    return table


def shared_bins(s1, s2, n_bins=10):
    """Make histogram bin edges that cover BOTH versions.
    If each version had its own bins, the two histograms couldn't be compared fairly."""
    low = min(s1.min(), s2.min())
    high = max(s1.max(), s2.max())
    return np.linspace(low, high, n_bins + 1)


def plot_distributions(history, column, v1, v2, n_bins=10):
    """Draw both versions' histograms on the same chart with the same bins."""
    s1 = history.get_version(v1)[column].dropna()
    s2 = history.get_version(v2)[column].dropna()
    if not pd.api.types.is_numeric_dtype(s1) or not pd.api.types.is_numeric_dtype(s2):
        raise ValueError("Histograms only work for numeric columns")

    bins = shared_bins(s1, s2, n_bins)
    plt.figure(figsize=(8, 4))
    plt.hist(s1, bins=bins, alpha=0.5, label=f"Version {v1}")
    plt.hist(s2, bins=bins, alpha=0.5, label=f"Version {v2}")
    plt.title(f"Distribution of '{column}'")
    plt.xlabel(column)
    plt.ylabel("Count")
    plt.legend()
    plt.tight_layout()
    plt.show()
    return bins