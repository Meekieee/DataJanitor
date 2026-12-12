import pandas as pd
from versions import ROW_ID


def same_value(a, b):
    """Compare two values. Two missing values (NaN/None) count as the same,
    because in pandas NaN == NaN is False."""
    if pd.isna(a) and pd.isna(b):
        return True
    return a == b


def get_cell_value(df, row_id, column):
    """Find a cell by row ID and column. Returns a message if it doesn't exist."""
    if column not in df.columns:
        return "(column removed)"
    match = df[df[ROW_ID] == row_id]
    if len(match) == 0:
        return "(row removed)"
    return match[column].iloc[0]


def get_cell_history(history, row_id, column):
    """Return a table showing the cell's value in each version
    and whether it changed compared to the version before it."""
    rows = []
    previous = None

    for v in history.versions:
        value = get_cell_value(v["data"], row_id, column)
        changed = previous is not None and not same_value(value, previous)
        rows.append({
            "version": v["number"],
            "note": v["note"],
            "value": value,
            "changed": changed,
        })
        previous = value

    return pd.DataFrame(rows)


def print_cell_history(history, row_id, column):
    """Print the history in a readable way."""
    table = get_cell_history(history, row_id, column)
    print(f"History of row {row_id}, column '{column}':")
    for _, r in table.iterrows():
        mark = "  <-- changed" if r["changed"] else ""
        print(f"  v{r['version']} ({r['note']}): {r['value']}{mark}")