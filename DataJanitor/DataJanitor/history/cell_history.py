"""Cell-level change history."""
import pandas as pd
from .versions import DatasetHistory


def _same_value(left, right):
    """Treat two missing values as equal."""
    if pd.isna(left) and pd.isna(right):
        return True
    return left == right


def get_cell_history(history, row_id, column):
    """Return a DataFrame showing a cell's value and change status per version."""
    if not isinstance(history, DatasetHistory):
        raise TypeError("history must be a DatasetHistory.")
    rows = []
    previous = None
    for version in history._versions:
        frame = version["data"]
        if column not in frame.columns:
            value = "(column removed)"
        else:
            match = frame.loc[frame[DatasetHistory.ROW_ID] == row_id, column]
            value = match.iloc[0] if not match.empty else "(row removed)"
        changed = bool(rows) and not _same_value(value, previous)
        rows.append({
            "version": version["number"], "note": version["note"],
            "value": value, "changed": changed
        })
        previous = value
    return pd.DataFrame(rows)
