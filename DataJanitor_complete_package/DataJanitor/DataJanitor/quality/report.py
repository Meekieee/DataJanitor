"""Dataset quality inspection and reporting."""
import pandas as pd
from ..loading import Dataset


class DataQualityReport:
    """Inspect missingness, duplicates, and column-level characteristics."""
    def __init__(self, dataset):
        if not isinstance(dataset, Dataset):
            raise TypeError("dataset must be a DataJanitor Dataset.")
        self._dataset = dataset

    def missing_values(self):
        """Return missing-value count and percentage for each column."""
        frame = self._dataset.get_data()
        rows = []
        total = len(frame)
        for column in frame.columns:
            count = int(frame[column].isna().sum())
            rows.append({"column": column, "missing": count,
                         "missing_percent": round(count / total * 100, 2) if total else 0.0})
        return pd.DataFrame(rows)

    def duplicate_count(self):
        """Return the number of duplicate rows."""
        return int(self._dataset.get_data().duplicated().sum())

    def column_summary(self):
        """Return dtype, non-missing count, unique count, and missing count."""
        frame = self._dataset.get_data()
        return pd.DataFrame([{
            "column": col, "dtype": str(frame[col].dtype),
            "non_missing": int(frame[col].count()),
            "unique": int(frame[col].nunique(dropna=True)),
            "missing": int(frame[col].isna().sum())
        } for col in frame.columns])

    def generate(self):
        """Generate a consolidated quality report dictionary."""
        frame = self._dataset.get_data()
        return {
            "shape": frame.shape,
            "duplicate_rows": self.duplicate_count(),
            "missing_values": self.missing_values(),
            "columns": self.column_summary(),
        }
