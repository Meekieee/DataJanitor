"""Statistical and categorical analysis implemented with Python operations."""
import math
import numbers
import pandas as pd
from .loading import Dataset


class Analyzer:
    """Compute descriptive statistics for columns in a Dataset."""
    def __init__(self, dataset):
        if not isinstance(dataset, Dataset):
            raise TypeError("dataset must be a DataJanitor Dataset.")
        self._dataset = dataset

    def _get_data(self):
        """Return the dataset DataFrame."""
        return self._dataset.get_data()

    def _check_column(self, column):
        """Return a column after checking that it exists."""
        data = self._get_data()
        if column not in data.columns:
            raise ValueError(f"Column '{column}' does not exist.")
        return data[column]

    def _get_numeric_column(self, column):
        """Return valid numeric values, excluding missing values and booleans."""
        values = []
        for value in self._check_column(column).tolist():
            if pd.isna(value):
                continue
            if isinstance(value, bool) or not isinstance(value, numbers.Real):
                raise TypeError(f"Column '{column}' must contain only numeric values.")
            values.append(float(value) if isinstance(value, numbers.Integral) else value)
        return values

    def mean(self, column):
        """Return the arithmetic mean, or None if no valid values exist."""
        values = self._get_numeric_column(column)
        return sum(values) / len(values) if values else None

    def median(self, column):
        """Return the median, or None if no valid values exist."""
        values = sorted(self._get_numeric_column(column))
        if not values:
            return None
        middle = len(values) // 2
        if len(values) % 2:
            return values[middle]
        return (values[middle - 1] + values[middle]) / 2

    def mode(self, column):
        """Return the most frequent non-missing value; ties use first appearance."""
        values = [v for v in self._check_column(column).tolist() if not pd.isna(v)]
        if not values:
            return None
        counts = {}
        for value in values:
            counts[value] = counts.get(value, 0) + 1
        return max(counts, key=counts.get)

    def min_value(self, column):
        """Return the minimum numeric value, or None for an empty column."""
        values = self._get_numeric_column(column)
        return min(values) if values else None

    def max_value(self, column):
        """Return the maximum numeric value, or None for an empty column."""
        values = self._get_numeric_column(column)
        return max(values) if values else None

    def standard_deviation(self, column, sample=True):
        """Return population or sample standard deviation; None if insufficient data."""
        values = self._get_numeric_column(column)
        required = 2 if sample else 1
        if len(values) < required:
            return None
        average = sum(values) / len(values)
        denominator = len(values) - 1 if sample else len(values)
        return math.sqrt(sum((value - average) ** 2 for value in values) / denominator)

    def value_counts(self, column, dropna=True):
        """Return a dictionary of value frequencies."""
        counts = {}
        for value in self._check_column(column).tolist():
            if dropna and pd.isna(value):
                continue
            key = "<NA>" if pd.isna(value) else value
            counts[key] = counts.get(key, 0) + 1
        return counts

    def unique_values(self, column, dropna=True):
        """Return unique values in first-seen order."""
        unique = []
        for value in self._check_column(column).tolist():
            if dropna and pd.isna(value):
                continue
            if not any((pd.isna(value) and pd.isna(old)) or value == old for old in unique):
                unique.append(value)
        return unique

    def missing_count(self, column):
        """Return the number of missing values in a column."""
        return int(self._check_column(column).isna().sum())

    def summarize(self):
        """Return a dictionary of descriptive statistics for every column."""
        result = {}
        for column in self._get_data().columns:
            series = self._check_column(column)
            non_missing = [v for v in series.tolist() if not pd.isna(v)]
            item = {
                "count": len(non_missing),
                "missing": len(series) - len(non_missing),
                "unique": len(self.unique_values(column)),
            }
            try:
                numeric = self._get_numeric_column(column)
            except TypeError:
                numeric = None
            if numeric is not None and numeric:
                item.update({
                    "mean": sum(numeric) / len(numeric),
                    "median": self.median(column),
                    "min": min(numeric),
                    "max": max(numeric),
                    "std": self.standard_deviation(column),
                })
            result[column] = item
        return result
