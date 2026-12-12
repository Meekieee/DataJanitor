import pandas as pd

class Analyzer:
    """
    Retrieves dataset information and performs statistical
    and categorical analysis on dataset columns.
    """

    def __init__(self, dataset):
        """Initialize the Analyzer with a dataset object."""
        self._dataset = dataset

    def _get_data(self):
        """Retrieve and validate the dataset."""
        data = self._dataset.get_data()

        if not isinstance(data, pd.DataFrame):
            raise TypeError("Dataset must provide a pandas DataFrame.")
        return data

    def _check_column(self, column):
        """Check whether a specified column exists."""
        data = self._get_data()

        if column not in data.columns:
            raise ValueError(f"Column '{column}' does not exist.")

        return data[column]

    def _get_numeric_column(self, column):
        """Retrieve numeric values and remove missing values."""
        series = self._check_column(column)

        values = []

        for value in series:
            if pd.isna(value):
                continue

            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError(
                    f"Column '{column}' must contain only numeric values.")
            values.append(value)
        return values

    def summarize(self):
        """Return basic descriptive statistics for the dataset."""
        data = self._get_data()

        summary = {}

        for column in data.columns:
            values = self._check_column(column).tolist()

            valid_values = [value for value in values if not pd.isna(value)]

            summary[column] = {
                "count": len(valid_values),
                "unique": len(set(valid_values)),}

            numeric_values = []

            for value in valid_values:
                if isinstance(value, bool) or not isinstance(value, (int, float)):
                    numeric_values = []
                    break
                numeric_values.append(value)

            if numeric_values:
                summary[column].update({
                    "mean": sum(numeric_values) / len(numeric_values),
                    "min": min(numeric_values),
                    "max": max(numeric_values),})
        return summary

    def mean(self, column):
        """Calculate the average of a numeric column."""
        values = self._get_numeric_column(column)

        if not values:
            return None

        return sum(values) / len(values)

    def median(self, column):
        """Calculate the median of a numeric column."""
        values = sorted(self._get_numeric_column(column))

        if not values:
            return None

        middle = len(values) // 2

        if len(values) % 2 == 0:
            return (values[middle - 1] + values[middle]) / 2

        return values[middle]

    def min_value(self, column):
        """Find the smallest value in a numeric column."""
        values = self._get_numeric_column(column)

        return min(values) if values else None

    def max_value(self, column):
        """Find the largest value in a numeric column."""
        values = self._get_numeric_column(column)

        return max(values) if values else None

    def value_counts(self, column):
        """Count the occurrences of each unique value."""
        values = self._check_column(column).tolist()

        counts = {}

        for value in values:
            if pd.isna(value):
                continue

            counts[value] = counts.get(value, 0) + 1

        return counts

    def unique_values(self, column):
        """Retrieve unique values from a specified column."""
        values = self._check_column(column).tolist()

        unique = []

        for value in values:
            if not pd.isna(value) and value not in unique:
                unique.append(value)
        return unique
