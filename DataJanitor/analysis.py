import math
from collections import Counter
from .loading import Dataset
from .utils import is_missing, is_numeric, values_equal

class Analyzer:
    """Compute descriptive statistics for columns in a Dataset."""
    def __init__(self, dataset):
        if not isinstance(dataset, Dataset):
            raise TypeError("dataset must be a DataJanitor Dataset.")
        self._dataset = dataset

    def _get_data(self):
        return self._dataset.get_data()

    def _check_column(self, column):
        data = self._get_data()
        if column not in data.columns:
            raise ValueError(f"Column '{column}' does not exist.")
        return data[column].tolist()

    def _get_numeric_column(self, column):
        values = self._check_column(column)
        valid = []
        for value in values:
            if is_missing(value):
                continue
            if not is_numeric(value):
                raise TypeError(f"Column '{column}' must contain only numeric values.")
            valid.append(value)
        return valid

    def mean(self, column):
        values = self._get_numeric_column(column)
        return sum(values) / len(values) if values else None

    def median(self, column):
        values = sorted(self._get_numeric_column(column))
        if not values:
            return None
        middle = len(values) // 2
        return values[middle] if len(values) % 2 else (values[middle - 1] + values[middle]) / 2

    def mode(self, column):
        values = [value for value in self._check_column(column) if not is_missing(value)]
        if not values:
            return None
        counts = Counter(values)
        highest = max(counts.values())
        return next(value for value in values if counts[value] == highest)

    def min_value(self, column):
        values = self._get_numeric_column(column)
        return min(values) if values else None

    def max_value(self, column):
        values = self._get_numeric_column(column)
        return max(values) if values else None

    def standard_deviation(self, column, sample=True):
        values = self._get_numeric_column(column)
        required = 2 if sample else 1
        if len(values) < required:
            return None
        average = sum(values) / len(values)
        denominator = len(values) - 1 if sample else len(values)
        variance = sum((value - average) ** 2 for value in values) / denominator
        return math.sqrt(variance)

    def value_counts(self, column, dropna=True):
        counts = {}
        for value in self._check_column(column):
            if is_missing(value):
                if dropna:
                    continue
                key = "<NA>"
            else:
                key = value
            try:
                counts[key] = counts.get(key, 0) + 1
            except TypeError as exc:
                raise TypeError("Column values must be hashable to calculate value counts.") from exc
        return counts

    def unique_values(self, column, dropna=True):
        unique = []
        for value in self._check_column(column):
            if is_missing(value) and dropna:
                continue
            if not any(values_equal(value, existing) for existing in unique):
                unique.append(value)
        return unique

    def missing_count(self, column):
        return sum(1 for value in self._check_column(column) if is_missing(value))

    def summarize(self):
        result = {}
        for column in self._get_data().columns:
            values = self._check_column(column)
            present = [value for value in values if not is_missing(value)]
            item = {
                "count": len(present),
                "missing": len(values) - len(present),
                "unique": len(self.unique_values(column)),
            }
            if present and all(is_numeric(value) for value in present):
                numeric = present
                item.update({
                    "mean": sum(numeric) / len(numeric),
                    "median": self.median(column),
                    "min": min(numeric),
                    "max": max(numeric),
                    "std": self.standard_deviation(column),
                })
            result[column] = item
        return result
