from io import StringIO
from pathlib import Path
import pandas as pd

class Dataset:
    """Encapsulate a pandas DataFrame and its optional source filepath."""
    def __init__(self, data=None, filepath=None):
        if data is None:
            data = pd.DataFrame()
        if not isinstance(data, pd.DataFrame):
            raise TypeError("data must be a pandas DataFrame.")
        self._data = data.copy()
        self._filepath = str(filepath) if filepath is not None else None

    @classmethod
    def load_csv(cls, filepath, **read_csv_kwargs):
        """Load a CSV file and return a Dataset."""
        path = Path(filepath)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")
        if not path.is_file():
            raise ValueError("The provided path is not a file.")
        try:
            frame = pd.read_csv(path, **read_csv_kwargs)
        except pd.errors.EmptyDataError as exc:
            raise ValueError("The CSV file contains no data.") from exc
        except pd.errors.ParserError as exc:
            raise ValueError("Unable to parse the CSV file.") from exc
        if len(frame.columns) == 0:
            raise ValueError("The CSV file has no columns.")
        return cls(frame, path)

    @classmethod
    def from_dataframe(cls, dataframe, filepath=None):
        """Create a Dataset from an existing DataFrame."""
        return cls(dataframe, filepath)

    def preview(self, n=5):
        """Return the first *n* rows."""
        if isinstance(n, bool) or not isinstance(n, int) or n < 0:
            raise ValueError("n must be a non-negative integer.")
        return self._data.head(n).copy()

    def get_columns(self):
        """Return column labels as a list."""
        return self._data.columns.tolist()

    def get_shape(self):
        """Return the (rows, columns) shape."""
        return self._data.shape

    def get_info(self):
        """Return DataFrame information as text."""
        buffer = StringIO()
        self._data.info(buf=buffer)
        return buffer.getvalue()

    def get_data(self, copy=True):
        """Return the dataset's DataFrame, as a copy to prevent unintended 
        modifications to the original data. Set copy=False to access and modify the internal DataFrame directly."""
        return self._data.copy() if copy else self._data

    def convert_type(self, column, dtype, errors="raise"):
        """Return a new Dataset with one column converted to *dtype*."""
        if column not in self._data.columns:
            raise ValueError(f"Column '{column}' does not exist.")
        frame = self._data.copy()
        frame[column] = frame[column].astype(dtype, errors=errors)
        return type(self)(frame, filepath=self._filepath)

    @property
    def filepath(self):
        """Return the source filepath, if known."""
        return self._filepath

    def __len__(self):
        """Return the number of rows."""
        return len(self._data)

    def __repr__(self):
        """Return a concise string representation of the Dataset, displaying its total number of rows and columns."""
        return f"Dataset(rows={len(self)}, columns={len(self._data.columns)})"

    def __getitem__(self, key):
        """Retrieve a column or subset of the dataset using pandas indexing. 
        Returns a copy of the result to prevent unintended modifications to the original data."""
        result = self._data[key]
        return result.copy() if hasattr(result, "copy") else result

    def __eq__(self, other):
        """Compare datasets by their tabular contents."""
        return isinstance(other, Dataset) and self._data.equals(other._data)
