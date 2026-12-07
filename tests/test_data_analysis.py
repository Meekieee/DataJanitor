
import pandas as pd
import pytest

from Data_Cleaning.data_loading import Dataset
from Data_Cleaning.data_analysis import Analyzer


@pytest.fixture
def sample_analyzer():
    data = pd.DataFrame({
        "Name": ["Michael", "James", "Claire", "Michael"],
        "Age": [20, 22, 21, 20],
        "Score": [85, 90, 95, 85]
    })

    dataset = Dataset(data)
    return Analyzer(dataset)


def test_summarize(sample_analyzer):
    result = sample_analyzer.summarize()

    assert isinstance(result, pd.DataFrame)
    assert "Age" in result.columns
    assert "Score" in result.columns


def test_mean(sample_analyzer):
    assert sample_analyzer.mean("Age") == 20.75


def test_median(sample_analyzer):
    assert sample_analyzer.median("Age") == 20.5


def test_min_value(sample_analyzer):
    assert sample_analyzer.min_value("Age") == 20


def test_max_value(sample_analyzer):
    assert sample_analyzer.max_value("Age") == 22


def test_value_counts(sample_analyzer):
    result = sample_analyzer.value_counts("Name")

    assert result["Michael"] == 2
    assert result["James"] == 1
    assert result["Claire"] == 1


def test_unique_values(sample_analyzer):
    result = sample_analyzer.unique_values("Name")

    assert result == ["Michael", "James", "Claire"]


def test_missing_column(sample_analyzer):
    with pytest.raises(ValueError):
        sample_analyzer.mean("Height")


def test_non_numeric_column(sample_analyzer):
    with pytest.raises(TypeError):
        sample_analyzer.mean("Name")


def test_invalid_dataset():
    dataset = Dataset("not a dataframe")
    analyzer = Analyzer(dataset)

    with pytest.raises(TypeError):
        analyzer.summarize()