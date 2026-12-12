"""Row filtering operations."""
import operator
import pandas as pd
from .base_processor import BaseProcessor
from .loading import Dataset


class Filter(BaseProcessor):
    """Filter a Dataset and return new Dataset objects."""
    _OPERATORS = {
        "==": operator.eq, "=": operator.eq, "!=": operator.ne,
        ">": operator.gt, ">=": operator.ge, "<": operator.lt, "<=": operator.le,
    }

    def process(self):
        """Default processing operation: remove rows with any missing value."""
        return self.filter_not_null()

    def _wrap(self, frame):
        """Wrap filtered rows in a Dataset."""
        return Dataset(frame.reset_index(drop=True), filepath=self._dataset.filepath)

    def filter_by_column(self, column, value):
        """Return rows where *column* equals *value*."""
        return self.filter_by_condition(column, "==", value)

    def filter_by_condition(self, column, condition, value):
        """Filter using ==, !=, >, >=, <, or <=."""
        data = self._dataset.get_data()
        if column not in data.columns:
            raise ValueError(f"Column '{column}' does not exist.")
        if condition not in self._OPERATORS:
            raise ValueError(f"Unsupported condition: {condition}")
        try:
            mask = self._OPERATORS[condition](data[column], value)
        except TypeError as exc:
            raise TypeError(f"Cannot apply {condition} to column '{column}'.") from exc
        return self._wrap(data.loc[mask.fillna(False)])

    def filter_between(self, column, lower, upper, inclusive=True):
        """Return rows with values between lower and upper bounds."""
        data = self._dataset.get_data()
        if column not in data.columns:
            raise ValueError(f"Column '{column}' does not exist.")
        if lower > upper:
            raise ValueError("lower must not exceed upper.")
        mask = data[column].between(lower, upper, inclusive="both" if inclusive else "neither")
        return self._wrap(data.loc[mask.fillna(False)])

    def filter_contains(self, column, text, case=False, na=False):
        """Return rows where a text column contains the supplied substring."""
        data = self._dataset.get_data()
        if column not in data.columns:
            raise ValueError(f"Column '{column}' does not exist.")
        mask = data[column].astype("string").str.contains(text, case=case, na=na, regex=False)
        return self._wrap(data.loc[mask])

    def filter_null(self, column=None):
        """Return rows with missing values in a column or anywhere in the row."""
        data = self._dataset.get_data()
        if column is not None:
            if column not in data.columns:
                raise ValueError(f"Column '{column}' does not exist.")
            mask = data[column].isna()
        else:
            mask = data.isna().any(axis=1)
        return self._wrap(data.loc[mask])

    def filter_not_null(self, column=None):
        """Return rows without missing values in a column or anywhere in the row."""
        data = self._dataset.get_data()
        if column is not None:
            if column not in data.columns:
                raise ValueError(f"Column '{column}' does not exist.")
            mask = data[column].notna()
        else:
            mask = data.notna().all(axis=1)
        return self._wrap(data.loc[mask])
