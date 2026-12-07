# DataJanitor

## What is DataJanitor?

### The Goal

Python library package designed to simplify and automate the process of cleaning and preparing datasets for analysis. It focuses on addressing common data quality problems, such as missing values, duplicate records, inconsistent data formats, incorrect data types, and unnecessary columns or rows.

The library will provide reusable functions and object-oriented classes that allow users to clean their datasets more efficiently without having to write repetitive code for every cleaning task. Users will be able to perform different data-cleaning operations through simple and organized methods, making the package easier to understand and use.

Developed using Object-Oriented Programming (OOP) principles, DataJanitor aims to demonstrate concepts such as encapsulation, inheritance, polymorphism, and abstraction in building a practical Python library. Its main goal is to help users transform raw and unorganized data into cleaner, more consistent, and analysis-ready datasets while reducing manual work and improving data quality.

### Features
- Data Loading
- Data Cleaning
- Basic Statistical Analysis
- Data Filtering
- Data Exporting

| Features | About | . |
| --- | --- | --- |
| Data Loading | Shows the dataset | . |
| Data Cleaning | Cleans the dataset | . |
| Basic Statistical Analysis | Uses basic stat analysis on the dataset such as mean median mode | . |
| Data Filtering | Filter the dataset | . |
| Data Exporting | Export the dataset after it has been modified | . |

### Requirements
- Python 3.9+
- Pandas

## Quick start

```python
from DataJanitor import Dataset, Cleaner, Analyzer, Filterer, CSVExporter

ds = Dataset("data/students.csv")
print(ds.preview())

Cleaner(ds).remove_duplicates()
print(Analyzer(ds).mean("Grade"))





```PACKAGE STRUCTURE:
DataJanitor/
│
├── DataJanitor/
│ ├── __init__.py
│ ├── data_loading.py
│ ├── data_cleaning.py
│ ├── data_analysis.py
│ ├── data_filtering.py
│ └── data_exporting.py
│
├── tests/
│ ├── test_data_loading.py
│ ├── test_data_cleaning.py
│ ├── test_data_analysis.py
│ ├── test_data_filtering.py
│ └── test_data_exporting.py
│
├── data/
│ └── students.csv
│
├── demo.py
├── README.md
├── LICENSE
├── requirements.txt
└── .gitignore





### Run tests
python -m pytest

