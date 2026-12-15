import operator
from .base_processor import BaseProcessor
from .loading import Dataset
from .utils import is_missing

class Filter(BaseProcessor):
    """Filter a Dataset and return new Dataset objects."""
    _OPERATORS = {
        "==": operator.eq, "=": operator.eq, "!=": operator.ne,
        ">": operator.gt, ">=": operator.ge, "<": operator.lt, "<=": operator.le,
    }

    def process(self):
        return self.filter_not_null()

    def _wrap_positions(self, data, positions):
        return Dataset(data.iloc[positions].reset_index(drop=True), filepath=self._dataset.filepath)

    def _column_values(self, column):
        data = self._dataset.get_data()
        if column not in data.columns:
            raise ValueError(f"Column '{column}' does not exist.")
        return data, data[column].tolist()

    def filter_by_column(self, column, value):
        return self.filter_by_condition(column, "==", value)

    def filter_by_condition(self, column, condition, value):
        data, values = self._column_values(column)
        if condition not in self._OPERATORS:
            raise ValueError(f"Unsupported condition: {condition}")
        compare = self._OPERATORS[condition]
        positions = []
        try:
            for index, item in enumerate(values):
                if not is_missing(item) and compare(item, value):
                    positions.append(index)
        except TypeError as exc:
            raise TypeError(f"Cannot apply {condition} to column '{column}'.") from exc
        return self._wrap_positions(data, positions)

    def filter_between(self, column, lower, upper, inclusive=True):
        data, values = self._column_values(column)
        if lower > upper:
            raise ValueError("lower must not exceed upper.")
        positions = []
        try:
            for index, item in enumerate(values):
                if is_missing(item):
                    continue
                inside = lower <= item <= upper if inclusive else lower < item < upper
                if inside:
                    positions.append(index)
        except TypeError as exc:
            raise TypeError(f"Values in column '{column}' cannot be compared to the supplied bounds.") from exc
        return self._wrap_positions(data, positions)

    def filter_contains(self, column, text, case=False, na=False):
        data, values = self._column_values(column)
        if not isinstance(text, str):
            raise TypeError("text must be a string.")
        needle = text if case else text.casefold()
        positions = []
        for index, item in enumerate(values):
            if is_missing(item):
                if na:
                    positions.append(index)
                continue
            candidate = str(item) if case else str(item).casefold()
            if needle in candidate:
                positions.append(index)
        return self._wrap_positions(data, positions)

    def filter_null(self, column=None):
        data = self._dataset.get_data()
        if column is not None:
            if column not in data.columns:
                raise ValueError(f"Column '{column}' does not exist.")
            values = data[column].tolist()
            positions = [i for i, value in enumerate(values) if is_missing(value)]
        else:
            rows = data.itertuples(index=False, name=None)
            positions = [i for i, row in enumerate(rows) if any(is_missing(value) for value in row)]
        return self._wrap_positions(data, positions)

    def filter_not_null(self, column=None):
        data = self._dataset.get_data()
        if column is not None:
            if column not in data.columns:
                raise ValueError(f"Column '{column}' does not exist.")
            values = data[column].tolist()
            positions = [i for i, value in enumerate(values) if not is_missing(value)]
        else:
            rows = data.itertuples(index=False, name=None)
            positions = [i for i, row in enumerate(rows) if all(not is_missing(value) for value in row)]
        return self._wrap_positions(data, positions)
