"""Dataset version and distribution comparison helpers."""
import pandas as pd
from ..analysis import Analyzer
from ..loading import Dataset


def compare_versions(history, first, second):
    """Return row/column counts and added/removed row identifiers between versions."""
    a = history.get_version(first, include_row_ids=True)
    b = history.get_version(second, include_row_ids=True)
    id_col = history.ROW_ID
    ids_a, ids_b = set(a[id_col]), set(b[id_col])
    return {
        "first_version": first, "second_version": second,
        "rows_added": sorted(ids_b - ids_a),
        "rows_removed": sorted(ids_a - ids_b),
        "first_shape": (len(a), len(a.columns) - 1),
        "second_shape": (len(b), len(b.columns) - 1),
    }


def compare_distributions(history, column, first, second):
    """Compare descriptive statistics for a column across two versions."""
    summaries = {}
    for version in (first, second):
        frame = history.get_version(version)
        if column not in frame.columns:
            raise ValueError(f"Column '{column}' is not present in version {version}.")
        analyzer = Analyzer(Dataset(frame))
        try:
            numeric = {
                "mean": analyzer.mean(column), "median": analyzer.median(column),
                "min": analyzer.min_value(column), "max": analyzer.max_value(column),
                "std": analyzer.standard_deviation(column),
            }
        except TypeError:
            numeric = {
                "count": int(frame[column].count()),
                "unique": int(frame[column].nunique()),
                "value_counts": analyzer.value_counts(column),
            }
        summaries[f"v{version}"] = numeric
    return pd.DataFrame(summaries)
