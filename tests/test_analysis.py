import pandas as pd
import pytest
from DataJanitor import Analyzer, Dataset

def test_numeric_statistics(sample_dataset):
    analyzer = Analyzer(sample_dataset)
    assert analyzer.mean("Grade") == 80
    assert analyzer.median("Grade") == 80
    assert analyzer.min_value("Grade") == 70
    assert analyzer.max_value("Grade") == 90

def test_categorical_analysis(sample_dataset):
    analyzer = Analyzer(sample_dataset)
    assert analyzer.value_counts("Course") == {"DS": 2, "IT": 2}
    assert analyzer.mode("Course") == "DS"

def test_missing_values_are_handled():
    analyzer = Analyzer(Dataset(pd.DataFrame({"value": [1.0, float("nan"), 3.0]})))
    assert analyzer.missing_count("value") == 1
    assert analyzer.mean("value") == 2

def test_invalid_column_and_non_numeric_mean(sample_dataset):
    with pytest.raises(ValueError):
        Analyzer(sample_dataset).mean("missing")
    with pytest.raises(TypeError):
        Analyzer(sample_dataset).mean("Name")
