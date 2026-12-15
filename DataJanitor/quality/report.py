"""Dataset quality inspection and before/after cleaning reports."""
import pandas as pd
from ..loading import Dataset
from ..utils import is_missing, normalized_value

class DataQualityReport:
    """Checks completeness, duplicate rows, and leading/trailing whitespace in text cells."""
    def __init__(self, dataset):
        if not isinstance(dataset, Dataset):
            raise TypeError("dataset must be a DataJanitor Dataset.")
        self._dataset = dataset

    def missing_values(self):
        """Return missing-value counts and percentages for each column."""
        frame = self._dataset.get_data()
        total = len(frame)
        rows = []
        for column in frame.columns:
            count = sum(1 for value in frame[column].tolist() if is_missing(value))
            rows.append({"column": column, "missing": count,
                         "missing_percent": round(count / total * 100, 2) if total else 0.0})
        return pd.DataFrame(rows, columns=["column", "missing", "missing_percent"])

    def duplicate_count(self):
        """Return the number of duplicate rows beyond each first occurrence."""
        frame = self._dataset.get_data()
        seen = set()
        duplicates = 0
        for row in frame.itertuples(index=False, name=None):
            key = tuple(normalized_value(value) for value in row)
            if key in seen:
                duplicates += 1
            else:
                seen.add(key)
        return duplicates

    def whitespace_count(self):
        """Count text cells with leading or trailing whitespace."""
        frame = self._dataset.get_data()
        return sum(
            1 for column in frame.columns for value in frame[column].tolist()
            if isinstance(value, str) and value != value.strip()
        )

    def completeness(self):
        """Return the percentage of non-missing cells (100 for no cells)."""
        frame = self._dataset.get_data()
        total = len(frame) * len(frame.columns)
        if total == 0:
            return 100.0
        present = sum(
            1 for column in frame.columns for value in frame[column].tolist()
            if not is_missing(value)
        )
        return round(present / total * 100, 2)

    def column_summary(self):
        """Return per-column type, completeness, missing, and unique counts."""
        frame = self._dataset.get_data()
        rows = []
        for column in frame.columns:
            values = frame[column].tolist()
            present = [value for value in values if not is_missing(value)]
            unique = []
            keys = set()
            for value in present:
                key = normalized_value(value)
                if key not in keys:
                    keys.add(key)
                    unique.append(value)
            rows.append({"column": column, "dtype": str(frame[column].dtype),
                         "non_missing": len(present), "unique": len(unique),
                         "missing": len(values) - len(present)})
        return pd.DataFrame(rows, columns=["column", "dtype", "non_missing", "unique", "missing"])

    def generate(self):
        """Return a structured quality report with dataset-wide metrics."""
        frame = self._dataset.get_data()
        return {
            "shape": frame.shape,
            "completeness_percent": self.completeness(),
            "duplicate_rows": self.duplicate_count(),
            "whitespace_cells": self.whitespace_count(),
            "missing_values": self.missing_values(),
            "columns": self.column_summary(),}

    def compare(self, other):
        """Compare this report with another report and summarize changes.

        Positive reductions mean fewer issues after processing. A negative
        reduction means the issue count increased.
        """
        if not isinstance(other, DataQualityReport):
            raise TypeError("other must be a DataQualityReport.")
        before = self.generate()
        after = other.generate()
        metrics = {
            "missing_values": (int(before["missing_values"]["missing"].sum()),
                               int(after["missing_values"]["missing"].sum())),
            "duplicate_rows": (before["duplicate_rows"], after["duplicate_rows"]),
            "whitespace_cells": (before["whitespace_cells"], after["whitespace_cells"]),
        }
        changes = {
            name: {"before": old, "after": new, "reduced_by": old - new}
            for name, (old, new) in metrics.items()}
        return {
            "before_shape": before["shape"],
            "after_shape": after["shape"],
            "before_completeness_percent": before["completeness_percent"],
            "after_completeness_percent": after["completeness_percent"],
            "completeness_change": round(after["completeness_percent"] - before["completeness_percent"], 2),
            "issues": changes,}
