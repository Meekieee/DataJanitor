
import unittest
import tempfile
import csv
from pathlib import Path

from DataJanitor.loading import Dataset


class TestDataset(unittest.TestCase):

    def setUp(self):
        """Creates a temporary CSV file for testing."""

        self.temp_dir = tempfile.TemporaryDirectory()
        self.filepath = Path(self.temp_dir.name) / "sample.csv"

        with open(self.filepath, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Name", "Age", "Grade"])
            writer.writerow(["Michael", 20, 90])
            writer.writerow(["Chris", 20, 98])
            writer.writerow(["Ralph", 19, 93])

        self.dataset = Dataset.load_csv(self.filepath)

    def tearDown(self):
        """Removes temporary files after testing."""
        self.temp_dir.cleanup()

    # Test CSV loading
    def test_load_csv(self):
        self.assertEqual(len(self.dataset), 3)

    # Test column names
    def test_get_columns(self):
        self.assertEqual(
            self.dataset.get_columns(),
            ["Name", "Age", "Grade"]
        )

    # Test dataset dimensions
    def test_get_shape(self):
        self.assertEqual(self.dataset.get_shape(), (3, 3))

    # Test preview
    def test_preview(self):
        preview = self.dataset.preview(2)
        self.assertEqual(len(preview), 2)

    # Test invalid preview value
    def test_invalid_preview(self):
        with self.assertRaises(ValueError):
            self.dataset.preview(-1)

    # Test accessing dataset information
    def test_get_info(self):
        info = self.dataset.get_info()
        self.assertIn("Name", info)
        self.assertIn("Age", info)

    # Test accessing actual data
    def test_get_data(self):
        data = self.dataset.get_data()
        self.assertEqual(len(data), 3)

    # Test accessing a column
    def test_getitem(self):
        column = self.dataset["Name"]
        self.assertEqual(len(column), 3)

    # Test representation
    def test_repr(self):
        result = repr(self.dataset)
        self.assertIn("Dataset", result)
        self.assertIn("rows=3", result)
        self.assertIn("columns=3", result)

    # Test missing file
    def test_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            Dataset.load_csv("nonexistent_file.csv")

    # Test empty CSV
    def test_empty_csv(self):
        empty_file = Path(self.temp_dir.name) / "empty.csv"
        empty_file.touch()

        with self.assertRaises(ValueError):
            Dataset.load_csv(empty_file)

    # Test invalid file path
    def test_path_is_directory(self):
        with self.assertRaises(ValueError):
            Dataset.load_csv(self.temp_dir.name)

if __name__ == "__main__":
    unittest.main()
