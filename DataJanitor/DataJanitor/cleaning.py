"""Non-destructive dataset cleaning operations."""
import pandas as pd
from .base_processor import BaseProcessor
from .loading import Dataset


class DataCleaner(BaseProcessor):
    """Create cleaned Dataset objects without mutating the source Dataset."""
    def _frame(self):
        """Return a working copy of the source data."""
        return self._dataset.get_data()

    def _wrap(self, frame):
        """Wrap a processed DataFrame as a Dataset."""
        return Dataset(frame, filepath=self._dataset.filepath)

    @staticmethod
    def _columns(frame, columns):
        """Normalize and validate optional column selections."""
        if columns is None:
            return None
        selected = [columns] if isinstance(columns, str) else list(columns)
        missing = [col for col in selected if col not in frame.columns]
        if missing:
            raise ValueError(f"Column(s) do not exist: {missing}")
        return selected

    def process(self):
        """Default processing operation: remove duplicate rows."""
        return self.remove_duplicates()

    def drop_missing(self, columns=None, how="any"):
        """Return a Dataset with rows containing selected missing values removed."""
        frame = self._frame()
        cols = self._columns(frame, columns)
        if how not in ("any", "all"):
            raise ValueError("how must be 'any' or 'all'.")
        return self._wrap(frame.dropna(subset=cols, how=how).reset_index(drop=True))

    def fill_missing(self, value, columns=None):
        """Return a Dataset with missing values replaced by *value*."""
        frame = self._frame()
        cols = self._columns(frame, columns)
        if isinstance(value, dict):
            self._columns(frame, list(value))
            frame = frame.fillna(value)
        elif cols is None:
            frame = frame.fillna(value)
        else:
            for col in cols:
                frame[col] = frame[col].fillna(value)
        return self._wrap(frame)

    def impute_column(self, column, strategy="mean"):
        """Fill a column's missing values using mean, median, or mode."""
        frame = self._frame()
        self._columns(frame, column)
        if strategy == "mean":
            if not pd.api.types.is_numeric_dtype(frame[column]):
                raise TypeError("Mean imputation requires a numeric column.")
            replacement = frame[column].mean()
        elif strategy == "median":
            if not pd.api.types.is_numeric_dtype(frame[column]):
                raise TypeError("Median imputation requires a numeric column.")
            replacement = frame[column].median()
        elif strategy == "mode":
            modes = frame[column].mode(dropna=True)
            if modes.empty:
                return self._wrap(frame)
            replacement = modes.iloc[0]
        else:
            raise ValueError("strategy must be 'mean', 'median', or 'mode'.")
        frame[column] = frame[column].fillna(replacement)
        return self._wrap(frame)

    def remove_duplicates(self, subset=None, keep="first", ignore_string_whitespace=True):
        """Return a Dataset with duplicate rows removed.

        When enabled, surrounding whitespace in string cells is ignored for
        duplicate detection; original retained values are not modified.
        """
        frame = self._frame()
        cols = self._columns(frame, subset)
        comparison = frame.copy()
        if ignore_string_whitespace:
            for col in comparison.select_dtypes(include=["object", "string"]).columns:
                comparison[col] = comparison[col].map(
                    lambda value: value.strip() if isinstance(value, str) else value
                )
        mask = comparison.duplicated(subset=cols, keep=keep)
        return self._wrap(frame.loc[~mask].reset_index(drop=True))

    def standardize_column_names(self, case="lower", strip=True, replace_spaces_with="_"):
        """Return a Dataset with normalized column labels."""
        if case not in ("lower", "upper", None):
            raise ValueError("case must be 'lower', 'upper', or None.")
        frame = self._frame()
        names = []
        for label in frame.columns:
            name = str(label).strip() if strip else str(label)
            if replace_spaces_with is not None:
                name = replace_spaces_with.join(name.split())
            if case == "lower":
                name = name.lower()
            elif case == "upper":
                name = name.upper()
            names.append(name)
        if len(set(names)) != len(names):
            raise ValueError("Standardizing column names would create duplicates.")
        frame.columns = names
        return self._wrap(frame)

    def clean_column_names(self):
        """Standardize column names to lowercase snake_case."""
        return self.standardize_column_names()

    def trim_strings(self, columns=None):
        """Strip surrounding whitespace from string values."""
        frame = self._frame()
        cols = self._columns(frame, columns) or frame.columns.tolist()
        for col in cols:
            frame[col] = frame[col].map(
                lambda value: value.strip() if isinstance(value, str) else value
            )
        return self._wrap(frame)

    def convert_type(self, column, dtype, errors="raise"):
        """Return a Dataset with one column converted to the requested dtype."""
        return self._dataset.convert_type(column, dtype, errors=errors)

    def drop_columns(self, columns):
        """Return a Dataset without the specified columns."""
        frame = self._frame()
        cols = self._columns(frame, columns)
        if not cols:
            raise ValueError("At least one column must be specified.")
        return self._wrap(frame.drop(columns=cols))

    def clean(self, remove_duplicates=True, drop_missing=False, trim_strings=True):
        """Run a configurable basic cleaning pipeline and return its result."""
        result = self._dataset
        cleaner = type(self)(result)
        if trim_strings:
            result = cleaner.trim_strings()
            cleaner = type(self)(result)
        if remove_duplicates:
            result = cleaner.remove_duplicates()
            cleaner = type(self)(result)
        if drop_missing:
            result = cleaner.drop_missing()
        return result
