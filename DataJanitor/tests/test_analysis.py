import pytest
from DataJanitor import Analyzer

def test_numeric_analysis(sample):
    analyzer = Analyzer(sample)
    assert analyzer.mean("Grade") == 80
    assert analyzer.median("Grade") == 80
    assert analyzer.min_value("Grade") == 70
    assert analyzer.max_value("Grade") == 90

def test_value_counts(sample):
    assert Analyzer(sample).value_counts("Course") == {"DS": 2, "IT": 2}

def test_analysis_invalid_column_or_type(sample):
    with pytest.raises(ValueError):
        Analyzer(sample).mean("missing")
    with pytest.raises(TypeError):
        Analyzer(sample).mean("Name")
