from .base_processor import BaseProcessor
from .loading import Dataset
from .analysis import Analyzer
from .utils import is_missing, is_numeric, normalized_value

class DataCleaner(BaseProcessor):
    """Create cleaned Dataset objects without mutating the source Dataset."""
    def _frame(self):
        return self._dataset.get_data()

    def _wrap(self, frame):
        return Dataset(frame, filepath=self._dataset.filepath)

    @staticmethod
    def _columns(frame, columns):
        if columns is None:
            return None
        selected = [columns] if isinstance(columns, str) else list(columns)
        missing = [column for column in selected if column not in frame.columns]
        if missing:
            raise ValueError(f"Column(s) do not exist: {missing}")
        return selected

    def process(self):
        return self.remove_duplicates()

    def drop_missing(self, columns=None, how="any"):
        frame = self._frame()
        cols = self._columns(frame, columns) or frame.columns.tolist()
        if how not in ("any", "all"):
            raise ValueError("how must be 'any' or 'all'.")
        keep_positions = []
        for position, row in enumerate(frame[cols].itertuples(index=False, name=None)):
            missing_count = sum(1 for value in row if is_missing(value))
            should_drop = missing_count > 0 if how == "any" else missing_count == len(cols)
            if not should_drop:
                keep_positions.append(position)
        return self._wrap(frame.iloc[keep_positions].reset_index(drop=True))

    def fill_missing(self, value, columns=None):
        frame = self._frame()
        cols = self._columns(frame, columns) or frame.columns.tolist()
        replacements = value if isinstance(value, dict) else {column: value for column in cols}
        self._columns(frame, list(replacements))
        for column, replacement in replacements.items():
            frame[column] = [replacement if is_missing(item) else item for item in frame[column].tolist()]
        return self._wrap(frame)

    def impute_column(self, column, strategy="mean"):
        frame = self._frame()
        self._columns(frame, column)
        analyzer = Analyzer(self._dataset)
        if strategy == "mean":
            values = [v for v in frame[column].tolist() if not is_missing(v)]
            if not values or not all(is_numeric(v) for v in values):
                raise TypeError("Mean imputation requires a numeric column with at least one value.")
            replacement = analyzer.mean(column)
        elif strategy == "median":
            values = [v for v in frame[column].tolist() if not is_missing(v)]
            if not values or not all(is_numeric(v) for v in values):
                raise TypeError("Median imputation requires a numeric column with at least one value.")
            replacement = analyzer.median(column)
        elif strategy == "mode":
            replacement = analyzer.mode(column)
            if replacement is None:
                return self._wrap(frame)
        else:
            raise ValueError("strategy must be 'mean', 'median', or 'mode'.")
        frame[column] = [replacement if is_missing(item) else item for item in frame[column].tolist()]
        return self._wrap(frame)

    def remove_duplicates(self, subset=None, keep="first", ignore_string_whitespace=True):
        frame = self._frame()
        cols = self._columns(frame, subset) or frame.columns.tolist()
        if keep not in ("first", "last", False):
            raise ValueError("keep must be 'first', 'last', or False.")
        rows = list(frame[cols].itertuples(index=False, name=None))
        keys = [tuple(normalized_value(v, strip_strings=ignore_string_whitespace) for v in row) for row in rows]
        if keep == "last":
            seen = set()
            keep_positions = []
            for position in range(len(keys) - 1, -1, -1):
                if keys[position] not in seen:
                    seen.add(keys[position])
                    keep_positions.append(position)
            keep_positions.sort()
        elif keep == "first":
            seen = set()
            keep_positions = []
            for position, key in enumerate(keys):
                if key not in seen:
                    seen.add(key)
                    keep_positions.append(position)
        else:
            counts = {}
            for key in keys:
                counts[key] = counts.get(key, 0) + 1
            keep_positions = [i for i, key in enumerate(keys) if counts[key] == 1]
        return self._wrap(frame.iloc[keep_positions].reset_index(drop=True))

    def standardize_column_names(self, case="lower", strip=True, replace_spaces_with="_"):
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
        return self.standardize_column_names()

    def trim_strings(self, columns=None):
        frame = self._frame()
        cols = self._columns(frame, columns) or frame.columns.tolist()
        for column in cols:
            frame[column] = [value.strip() if isinstance(value, str) else value for value in frame[column].tolist()]
        return self._wrap(frame)

    def convert_type(self, column, dtype, errors="raise"):
        return self._dataset.convert_type(column, dtype, errors=errors)

    def drop_columns(self, columns):
        frame = self._frame()
        cols = self._columns(frame, columns)
        if not cols:
            raise ValueError("At least one column must be specified.")
        return self._wrap(frame.drop(columns=cols))

    def clean(self, remove_duplicates=True, drop_missing=False, trim_strings=True):
        result = self._dataset
        if trim_strings:
            result = type(self)(result).trim_strings()
        if remove_duplicates:
            result = type(self)(result).remove_duplicates()
        if drop_missing:
            result = type(self)(result).drop_missing()
        return result
