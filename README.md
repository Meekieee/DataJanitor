
DataJanitor

A lightweight Python library for dataset preparation and management.

Overview

DataJanitor is a beginner-friendly Python library built on pandas that simplifies common dataset preparation tasks. It provides reusable classes and methods for loading, inspecting, analyzing, filtering, cleaning, and exporting tabular datasets.

The library aims to help students, beginner programmers, and aspiring data analysts perform common data operations through a more organized and reusable interface.

Features

- Dataset Loading: Load CSV files and access dataset contents.
- Dataset Inspection: Preview records, retrieve column names, and examine dataset dimensions and information.
- Data Analysis: Generate descriptive statistics and calculate mean, median, minimum, maximum, value counts, and unique values.
- Data Filtering: Filter records by column values and identify rows containing or excluding missing values.
- Data Cleaning: Perform supported data-cleaning operations.
- Data Exporting: Export datasets using the formats supported by the implemented exporters.

Requirements

- Python 3.10 or later (adjust to your tested Python version)
- pandas

Installation

Install the required dependency:

pip install pandas

Usage

Loading a dataset

from Data_Cleaning.data_loading import Dataset

dataset = Dataset.load_csv("students.csv")

print(dataset.preview())
print(dataset.get_columns())
print(dataset.get_shape())

Analyzing a dataset

from Data_Cleaning.data_analysis import Analyzer

analyzer = Analyzer(dataset)

print(analyzer.summarize())
print(analyzer.mean("Score"))
print(analyzer.median("Score"))

Filtering a dataset

from Data_Cleaning.data_filtering import Filter

filterer = Filter(dataset.get_data())

result = filterer.filter_by_column("Name", "Michael")

print(result)

Running Tests

Install pytest:

pip install pytest

Run the test suite:

python -m pytest tests/ -v

Project Structure

DataJanitor/
├── Data_Cleaning/
├── tests/
├── demo.py
├── README.md
├── requirements.txt
├── pyproject.toml
└── LICENSE

Purpose

DataJanitor organizes frequently used dataset preparation operations into reusable Python classes. It builds on pandas rather than replacing it, providing a simpler interface for common tasks.

License

This project is distributed under the MIT License, subject to the license included in this repository.


DataJanitor

## What is DataJanitor?

### The Goal

Python library package designed to simplify and automate the process of cleaning and preparing datasets for analysis. It focuses on addressing common data quality problems, such as missing values, duplicate records, inconsistent data formats, incorrect data types, and unnecessary columns or rows.

The library will provide reusable functions and object-oriented classes that allow users to clean their datasets more efficiently without having to write repetitive code for every cleaning task. Users will be able to perform different data-cleaning operations through simple and organized methods, making the package easier to understand and use.

Developed using Object-Oriented Programming (OOP) principles, DataJanitor aims to demonstrate concepts such as encapsulation, inheritance, polymorphism, and abstraction in building a practical Python library. Its main goal is to help users transform raw and unorganized data into cleaner, more consistent, and analysis-ready datasets while reducing manual work and improving data quality.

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
