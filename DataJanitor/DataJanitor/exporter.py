"""Export Dataset contents to common tabular formats."""
from pathlib import Path
import pandas as pd
from .loading import Dataset


class DataExporter:
    """Export a Dataset or DataFrame to CSV, Excel, or JSON."""
    def __init__(self, data):
        if isinstance(data, Dataset):
            data = data.get_data()
        if not isinstance(data, pd.DataFrame):
            raise TypeError("data must be a DataJanitor Dataset or pandas DataFrame.")
        self._data = data.copy()

    def _validate_path(self, filename, suffix):
        """Validate and return an output path with the expected suffix."""
        path = Path(filename)
        if path.suffix.lower() != suffix:
            raise ValueError(f"Filename must end in {suffix}.")
        path.parent.mkdir(parents=True, exist_ok=True)
        return path

    def export_csv(self, filename):
        """Write data to a CSV file and return its path."""
        path = self._validate_path(filename, ".csv")
        self._data.to_csv(path, index=False)
        return path

    def export_excel(self, filename):
        """Write data to an Excel workbook and return its path."""
        path = self._validate_path(filename, ".xlsx")
        self._data.to_excel(path, index=False)
        return path

    def export_json(self, filename):
        """Write data as a JSON records array and return its path."""
        path = self._validate_path(filename, ".json")
        self._data.to_json(path, orient="records", indent=4)
        return path
