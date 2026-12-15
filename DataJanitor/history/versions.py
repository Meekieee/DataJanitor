from collections import defaultdict, deque
import pandas as pd
from ..loading import Dataset
from ..utils import normalized_value

class DatasetHistory:
    """Keep snapshots of a Dataset and support rollback.

    Existing rows are matched across snapshots using their values (with
    surrounding string whitespace ignored). This is a lightweight in-memory
    history feature.
    """
    ROW_ID = "__datajanitor_row_id__"

    def __init__(self, dataset):
        if isinstance(dataset, Dataset):
            frame = dataset.get_data()
        elif isinstance(dataset, pd.DataFrame):
            frame = dataset.copy()
        else:
            raise TypeError("dataset must be a Dataset or DataFrame.")
        if self.ROW_ID in frame.columns:
            raise ValueError(f"'{self.ROW_ID}' is reserved for history tracking.")
        self._versions = []
        frame = frame.copy()
        frame.insert(0, self.ROW_ID, range(len(frame)))
        self.save_version(frame, "Original data")

    @property
    def versions(self):
        """Return defensive copies of version metadata and data."""
        return [{"number": item["number"], "note": item["note"],
                 "data": item["data"].copy()} for item in self._versions]

    @staticmethod
    def _row_key(row):
        """Create a hashable row key and normalize missing values consistently."""
        return tuple(normalized_value(value, strip_strings=True) for value in row)

    def save_version(self, dataset, note):
        """Save a new snapshot and return its sequential version number."""
        if isinstance(dataset, Dataset):
            frame = dataset.get_data()
        elif isinstance(dataset, pd.DataFrame):
            frame = dataset.copy()
        else:
            raise TypeError("dataset must be a Dataset or DataFrame.")

        if self.ROW_ID not in frame.columns:
            if self._versions:
                previous = self._versions[-1]["data"]
                available = defaultdict(deque)
                for old_row in previous.itertuples(index=False, name=None):
                    row_id, *values = old_row
                    key = self._row_key(values)
                    available[key].append(int(row_id))
                next_id = int(previous[self.ROW_ID].max() + 1) if not previous.empty else 0
                index_to_id = {
                    index: int(row_id)
                    for index, row_id in zip(previous.index, previous[self.ROW_ID].tolist())
                }
                used = set()
                ids = []
                for index, row in zip(frame.index, frame.itertuples(index=False, name=None)):
                    key = self._row_key(row)
                    if available[key]:
                        row_id = available[key].popleft()
                    elif index in index_to_id and index_to_id[index] not in used:
                        # Positional/index fallback lets callers record edits to
                        # an existing row when its index has been preserved.
                        row_id = index_to_id[index]
                    else:
                        row_id = next_id
                        next_id += 1
                    used.add(row_id)
                    ids.append(row_id)
                frame.insert(0, self.ROW_ID, ids)
            else:
                frame.insert(0, self.ROW_ID, range(len(frame)))

        number = len(self._versions) + 1
        self._versions.append({"number": number, "note": str(note), "data": frame.copy()})
        return number

    def get_version(self, number, include_row_ids=False):
        """Return a copy of a selected version."""
        if isinstance(number, bool) or not isinstance(number, int) or not 1 <= number <= len(self._versions):
            raise ValueError(f"Version {number} does not exist.")
        frame = self._versions[number - 1]["data"].copy()
        if not include_row_ids:
            frame = frame.drop(columns=[self.ROW_ID], errors="ignore")
        return frame

    def current(self):
        """Return the latest version as a DataFrame copy."""
        return self.get_version(len(self._versions))

    def list_versions(self):
        """Return version number, note, row count, and user column count."""
        return pd.DataFrame([{
            "version": v["number"], "note": v["note"],
            "rows": len(v["data"]), "columns": len(v["data"].columns) - 1
        } for v in self._versions])

    def rollback(self, number, note=None):
        """Save a previous version as a new version without deleting history."""
        if isinstance(number, bool) or not isinstance(number, int) or not 1 <= number <= len(self._versions):
            raise ValueError(f"Version {number} does not exist.")
        frame = self._versions[number - 1]["data"].copy()
        return self.save_version(frame, note or f"Rollback to version {number}")

    def cell_history(self, row_id, column):
        """Return the value of a cell across all versions."""
        from .cell_history import get_cell_history
        return get_cell_history(self, row_id, column)
