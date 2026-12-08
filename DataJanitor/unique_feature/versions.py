import json
import pandas as pd

ROW_ID = "_row_id"

def load_file(path):
    """Load a CSV or JSON file into a DataFrame and add row IDs."""
    if path.endswith(".csv"):
        df = pd.read_csv(path)
    elif path.endswith(".json"):
        with open(path) as f:
            data = json.load(f)
        df = pd.json_normalize(data)
    else:
        raise ValueError("Only .csv and .json files are supported")

    df[ROW_ID] = range(len(df))
    return df


class DatasetHistory:
    """Stores every saved version of a dataset."""

    def __init__(self, df):
        self.save_version(df, "Original data")

    def save_version(self, df, note):
        """Save a copy of the dataset as a new version."""
        number = len(self.versions) + 1
        self.versions.append({"number": number, "note": note, "data": df.copy()})
        return number

    def get_version(self, number):
        """Return a copy of a version, so the saved one can't be changed by accident."""
        if number < 1 or number > len(self.versions):
            raise ValueError(f"Version {number} does not exist")
        return self.versions[number - 1]["data"].copy()

    def current(self):
        """Return a copy of the latest version."""
        return self.get_version(len(self.versions))

    def list_versions(self):
        """Return a table of all versions with their row and column counts."""
        rows = []
        for v in self.versions:
            rows.append({
                "version": v["number"],
                "note": v["note"],
                "rows": len(v["data"]),
                "columns": len(v["data"].columns) - 1,
            })
        return pd.DataFrame(rows)

    def rollback(self, number):
        """Restore an old version by saving it again as a NEW version.
        Nothing is deleted, so the user can still see what they rolled back from."""
        old_data = self.get_version(number)
        return self.save_version(old_data, f"Rollback to version {number}")