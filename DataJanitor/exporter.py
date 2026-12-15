"""Export Dataset contents to CSV, Excel, or JSON."""
import csv
import json
from pathlib import Path
import pandas as pd
from .loading import Dataset

class DataExporter:
    """Export data from a Dataset object or pandas DataFrame to different file formats."""
    def __init__(self, data):
        if isinstance(data, Dataset):
            data = data.get_data()
        if not isinstance(data, pd.DataFrame):
            raise TypeError("data must be a DataJanitor Dataset or pandas DataFrame.")
        self._data = data.copy()

    def _validate_path(self, filename, suffix):
        path = Path(filename)
        if path.suffix.lower() != suffix:
            raise ValueError(f"Filename must end in {suffix}.")
        path.parent.mkdir(parents=True, exist_ok=True)
        return path

    def export_csv(self, filename):
        """Write data to CSV using Python's csv module and return its path."""
        path = self._validate_path(filename, ".csv")
        records = self._data.to_dict(orient="records")
        with path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=list(self._data.columns))
            writer.writeheader()
            writer.writerows(records)
        return path

    def export_excel(self, filename):
        """Write data to an Excel workbook (requires openpyxl)."""
        path = self._validate_path(filename, ".xlsx")
        try:
            self._data.to_excel(path, index=False)
        except ImportError as exc:
            raise ImportError("Excel export requires openpyxl. Install it with: pip install datajanitor[excel]") from exc
        return path

    def export_json(self, filename):
        """Write data as a JSON records array using Python's json module."""
        path = self._validate_path(filename, ".json")
        records = self._data.to_dict(orient="records")
        with path.open("w", encoding="utf-8") as file:
            json.dump(records, file, indent=4, ensure_ascii=False, default=str)
        return path