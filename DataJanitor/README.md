# DataJanitor

**DataJanitor** is a reusable Python package for loading, inspecting, cleaning, analyzing, filtering, exporting, and tracking tabular datasets. It is designed as an educational data-preparation library using object-oriented programming.

## Features

- **Dataset management:** Load CSV files, preview data, inspect columns and dimensions, convert column types.
- **Data cleaning:** Remove duplicates, handle missing values, impute values, trim strings, standardize column names, and drop columns.
- **Analysis:** Calculate mean, median, mode, minimum, maximum, standard deviation, frequencies, unique values, and summaries.
- **Filtering:** Filter by equality, comparison operators, ranges, text matches, and missing-value status.
- **Exporting:** Export to CSV, Excel, and JSON.
- **Dataset history:** Save snapshots, list versions, compare versions, inspect cell history, and roll back to an earlier version.
- **Cell history:** Track how an individual cell changes across saved dataset versions.
- **Distribution comparison:** Compare dataset versions and examine changes in a column’s statistical distribution.

## Requirements

- Python 3.9+
- pandas 2.0+
- openpyxl (only needed for Excel export)

## Installation from source

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd DataJanitor
python -m pip install -e .
```

When the package is published, install it using:

```bash
python -m pip install DataJanitor
```

The PyPI distribution name must be checked for availability before publication.

## Quick start

```python
from DataJanitor import Dataset, DataCleaner, Analyzer, Filter, DataExporter

dataset = Dataset.load_csv("data/students.csv")
cleaned = DataCleaner(dataset).clean(remove_duplicates=True)

analyzer = Analyzer(cleaned)
print(analyzer.mean("Grade"))

high_grades = Filter(cleaned).filter_by_condition("Grade", ">=", 85)
DataExporter(high_grades).export_csv("high_grades.csv")
```

## Dataset history

```python
from DataJanitor import Dataset, DatasetHistory, DataCleaner

dataset = Dataset.load_csv("data/students.csv")
history = DatasetHistory(dataset)

cleaned = DataCleaner(dataset).remove_duplicates()
history.save_version(cleaned, "Removed duplicate rows")

print(history.list_versions())
print(history.cell_history(0, "Grade"))
history.rollback(1)
```

History is held in memory for the lifetime of the `DatasetHistory` object. It is not a persistent database or an audit log across program restarts.

### Distribution comparison

```python
from DataJanitor import Dataset, DataCleaner, DatasetHistory
from DataJanitor import compare_versions, compare_distributions

dataset = Dataset.load_csv("data/students.csv")
cleaned = DataCleaner(dataset).remove_duplicates()
history = DatasetHistory(dataset)
history.save_version(cleaned, "Cleaned dataset")
print(compare_versions(history, 1, 2))
print(compare_distributions(history, "Grade", 1, 2))
```

`distribution_comparison.py` contains helpers for comparing saved versions and comparing numeric or categorical column distributions across versions.

## Run the demonstration

From the repository root:

```bash
python demo.py
```

The script reads `data/students.csv` and writes example outputs to `demo_output/`.

## Build and publish

Check that the normalized project name `datajanitor` is available on PyPI before
publishing. Create and verify your PyPI and TestPyPI accounts first.

```bash
python -m pip install --upgrade build twine
python -m build
python -m twine check dist/*
```

Upload to TestPyPI first:

```bash
python -m twine upload --repository testpypi dist/*
```

Test installation from TestPyPI in a clean environment. Only after successful
verification should the group upload to the production PyPI account:

```bash
python -m twine upload dist/*
```

Never commit PyPI API tokens or passwords to GitHub. Use Twine's interactive
credential prompt or a securely configured token.

## Run tests

```bash
python -m pip install -e ".[dev]"
python -m pytest -v
```

## OOP design

- **Encapsulation:** Internal state is held in protected attributes such as `_data` and `_dataset`.
- **Abstraction:** `BaseProcessor` defines the abstract `process()` contract.
- **Inheritance:** `DataCleaner` and `Filter` inherit from `BaseProcessor`.
- **Polymorphism:** Both child classes override `process()` with different default processing behavior.
- **Composition:** Processors, analyzers, exporters, and history objects hold or operate on Dataset instances.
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
│   ├── history/
│   │   ├── versions.py
│   │   └── cell_history.py
│   └── distribution_comparison.py
├── data/
├── tests/
├── demo.py
├── pyproject.toml
├── requirements.txt
└── LICENSE
```

## Contributors

- Jeryl Crisostomo
- Ralph Loience Rapliza
- Michael Brian Chavez
- Clark Jay Arizalita
- Louige Cordova

## License

Distributed under the MIT License. See [LICENSE](LICENSE).
