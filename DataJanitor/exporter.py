import pandas as pd
from pathlib import Path


class DataExporter:

    def __init__(self, data):

        if not isinstance(data, pd.DataFrame):
            raise TypeError("Data must be a pandas DataFrame.")

        self._data = data

    def export_csv(self, filename):

        path = Path(filename)
        if path.suffix.lower() != ".csv":
            raise ValueError("Filename must end in .csv")

        self._data.to_csv(path, index=False)
        return path

    def export_excel(self, filename):

        path = Path(filename)
        if path.suffix.lower() != ".xlsx":
            raise ValueError("Filename must end in .xlsx")

        self._data.to_excel(path, index=False)
        return path

    def export_json(self, filename):

        path = Path(filename)
        if path.suffix.lower() != ".json":
            raise ValueError("Filename must end in .json")

        self._data.to_json(path, orient="records", indent=4)
        return path
