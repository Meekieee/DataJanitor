# DataJanitor

**DataJanitor** is an object-oriented Python toolkit for preparing tabular data. It helps users load and inspect CSV datasets, identify common quality issues, clean data, analyze and filter records, compare dataset versions, and export results. Its central idea is that cleaning should be transparent: users can inspect a quality report before and after processing to understand what changed.

## Features

- **Dataset loading and inspection** — load CSV files, preview records, inspect shape and columns, and safely access the underlying DataFrame.
- **Data cleaning** — trim text whitespace, standardize column names, remove duplicates, handle missing values, impute values, convert types, and remove columns.
- **Data analysis** — calculate mean, median, mode, minimum, maximum, standard deviation, value counts, unique values, missing counts, and column summaries.
- **Data filtering** — filter by comparison conditions, ranges, text matches, and missing-value status.
- **Quality reports** — measure completeness, missing values, duplicate rows, and whitespace issues; compare before-and-after reports to show improvements or regressions.
- **Dataset version history** — save in-memory snapshots, inspect cell-level changes, and roll back by creating a new version.
- **Distribution comparison** — compare numeric summaries or categorical frequencies across saved versions.
- **Exporting** — export datasets to CSV and JSON using Python's standard library, or Excel with the optional `openpyxl` dependency.

## Requirements and pandas usage

- Python 3.9 or newer
- pandas 2.0 or newer
- `openpyxl` is optional and only needed for Excel export.

DataJanitor uses pandas DataFrames as its public tabular storage and return format, and pandas handles CSV loading and Excel output. However, the core cleaning, filtering, numeric statistics, missing-value checks, duplicate detection, quality metrics, CSV export, and JSON export are implemented with ordinary Python operations. The package does **not** claim to be pandas-independent.

## Installation

Install from the project folder:

```bash
python -m pip install .
```

For development and tests:

```bash
python -m pip install -e ".[dev]"
```

For Excel export:

```bash
python -m pip install "datajanitor[excel]"
```

## Quick start

```python
from DataJanitor import (
    Dataset, DataQualityReport, DataCleaner,
    Analyzer, Filter, DataExporter,
)

# Load and inspect a CSV
dataset = Dataset.load_csv("students.csv")
print(dataset.preview())

# Report the original dataset quality
before = DataQualityReport(dataset)
print(before.generate())

# Clean without modifying the original Dataset
trimmed = DataCleaner(dataset).trim_strings()
cleaned = DataCleaner(trimmed).remove_duplicates()

# See what changed
comparison = before.compare(DataQualityReport(cleaned))
print(comparison)

# Analyze and filter the cleaned data
analyzer = Analyzer(cleaned)
print(analyzer.summarize())
filtered = Filter(cleaned).filter_by_condition("Grade", ">=", 80)

# Export the result
DataExporter(filtered).export_csv("filtered_students.csv")
```

Replace `Grade` with a column that exists in your own dataset when using the filtering example.

## Quality reports

`DataQualityReport.generate()` returns:

- Dataset shape
- Overall completeness percentage
- Missing-value count and percentage per column
- Duplicate-row count
- Text cells with leading or trailing whitespace
- A per-column summary of data type, non-missing values, unique values, and missing values

Compare two reports to see the change in common quality indicators:

```python
before = DataQualityReport(dataset)
trimmed = DataCleaner(dataset).trim_strings()
cleaned = DataCleaner(trimmed).remove_duplicates()
after = DataQualityReport(cleaned)

print(before.compare(after))
```

The report measures common structural issues; it cannot determine whether a value is factually correct or appropriate for a particular research question.

## Version history and distribution comparison

```python
from DataJanitor import Dataset, DatasetHistory, DataCleaner, compare_versions

dataset = Dataset.load_csv("students.csv")
history = DatasetHistory(dataset)  # saves version 1
trimmed = DataCleaner(dataset).trim_strings()
cleaned = DataCleaner(trimmed).remove_duplicates()
history.save_version(cleaned, "Trimmed text and removed duplicate rows")

print(history.list_versions())
print(compare_versions(history, 1, 2))
print(history.cell_history(0, "Grade"))
print(history.rollback(1))  # saves the old snapshot as a new version
```

History is kept in memory while the `DatasetHistory` object exists. It is not a database and does not persist between program runs. Row matching is best-effort when rows are edited or reordered; applications needing a permanent audit trail should maintain their own stable record identifiers.

## Run the demonstration

Run with the bundled sample CSV:

```bash
python demo.py
```

Run it with your own CSV file:

```bash
python demo.py path/to/your_data.csv
python demo.py "C:/Users/YourName/Desktop/sales.csv" --output-dir results
```

The demonstration does not require fixed column names. It identifies available numeric columns from the package's own summary results and skips numeric-only examples when no numeric column exists. It prints the before-and-after quality report and writes CSV/JSON examples into `demo_output/` by default.

You can also run the installed command:

```bash
datajanitor-demo path/to/your_data.csv
```

## Tests

```bash
python -m pip install -e ".[dev]"
python -m pytest -v
```

Tests use small generated CSVs and datasets to cover loading, cleaning, analysis, filtering, exporting, quality reporting, and version history. Passing the included tests is useful evidence, not a guarantee that every possible CSV dialect or malformed file is supported.

## Build and validate before publishing

```bash
python -m pip install --upgrade build twine
python -m build
python -m twine check dist/*
```

Install the built wheel in a clean virtual environment and run the demo and tests there. Upload to TestPyPI first, verify installation, and only then publish to PyPI. Never commit API tokens or passwords to the repository.

## Object-oriented design

- **Encapsulation:** dataset and processor state is stored in protected attributes such as `_data` and `_dataset`.
- **Abstraction:** `BaseProcessor` defines the abstract `process()` operation.
- **Inheritance:** `DataCleaner` and `Filter` inherit from `BaseProcessor`.
- **Polymorphism:** both processors implement `process()` with behavior appropriate to their role.
- **Composition:** analysis, cleaning, quality reporting, exporting, and history work with `Dataset` objects.
- **Dunder methods:** `Dataset` implements `__len__`, `__repr__`, `__getitem__`, and `__eq__`.

## Project structure

```text
DataJanitor/
├── DataJanitor/
│   ├── __init__.py
│   ├── loading.py
│   ├── base_processor.py
│   ├── cleaning.py
│   ├── analysis.py
│   ├── filtering.py
│   ├── exporter.py
│   ├── quality/
│   ├── history/
│   ├── utils/
│   └── data/
├── tests/
├── demo.py
├── pyproject.toml
├── setup.py
├── MANIFEST.in
├── README.md
└── LICENSE
```

## Contributors

- Jeryl Crisostomo
- Ralph Loience Rapliza
- Michael Brian Chavez
- Clark Jay Arizalita
- Louige Cordova

## License

MIT License. See [LICENSE](LICENSE).
