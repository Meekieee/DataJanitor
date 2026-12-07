import pandas as pd
import pytest

from Data_Cleaning.data_cleaning import DataCleaner
from Data_Cleaning.data_loading import Dataset


@pytest.fixture
def sample_cleaner():
    data = pd.DataFrame({
        "Name": [" Michael ", "James", "Michael", "Claire"],
        "Age": [20, None, 20, 22],
        "Score": ["85", "90", "85", None],
    })
    dataset = Dataset(data)
    return DataCleaner(dataset)


def test_drop_missing_all_columns(sample_cleaner):
    cleaned = sample_cleaner.drop_missing()
    result = cleaned.get_data()

    assert isinstance(cleaned, Dataset)
    assert len(result) == 2
    assert result["Age"].isnull().sum() == 0


def test_drop_missing_specific_column(sample_cleaner):
    cleaned = sample_cleaner.drop_missing(columns="Age")
    result = cleaned.get_data()

    assert len(result) == 3
    assert not result["Age"].isnull().any()


def test_fill_missing(sample_cleaner):
    cleaned = sample_cleaner.fill_missing(0, columns="Age")
    result = cleaned.get_data()

    assert result["Age"].tolist() == [20.0, 0.0, 20.0, 22.0]


def test_impute_column_mean(sample_cleaner):
    cleaned = sample_cleaner.impute_column("Age", strategy="mean")
    result = cleaned.get_data()

    assert result["Age"].iloc[1] == pytest.approx(20.6666667)


def test_impute_column_median(sample_cleaner):
    cleaned = sample_cleaner.impute_column("Age", strategy="median")
    result = cleaned.get_data()

    assert result["Age"].iloc[1] == 20.0


def test_impute_column_invalid_strategy(sample_cleaner):
    with pytest.raises(ValueError):
        sample_cleaner.impute_column("Age", strategy="invalid")


def test_remove_duplicates(sample_cleaner):
    trimmed = sample_cleaner.trim_strings(columns="Name")
    cleaned = DataCleaner(trimmed).remove_duplicates(subset=["Name", "Age"])
    result = cleaned.get_data()

    assert len(result) == 3


def test_clean_column_names():
    data = pd.DataFrame({" First Name ": [1], "Total Score": [2]})
    cleaner = DataCleaner(Dataset(data))

    cleaned = cleaner.clean_column_names()
    assert cleaned.get_columns() == ["first_name", "total_score"]


def test_trim_strings(sample_cleaner):
    cleaned = sample_cleaner.trim_strings(columns="Name")
    result = cleaned.get_data()

    assert result["Name"].iloc[0] == "Michael"


def test_clean_column_names():
    data = pd.DataFrame({" First Name ": [1], "Total Score": [2]})
    cleaner = DataCleaner(Dataset(data))

    cleaned = cleaner.standardize_column_names()
    assert cleaned.get_columns() == ["first_name", "total_score"]


def test_convert_type(sample_cleaner):
    without_missing = sample_cleaner.drop_missing(columns="Score")
    cleaned = DataCleaner(without_missing).convert_type("Score", int)
    result = cleaned.get_data()

    assert result["Score"].tolist() == [85, 90, 85]
    assert pd.api.types.is_integer_dtype(result["Score"])

def test_drop_columns(sample_cleaner):
    cleaned = sample_cleaner.drop_columns("Score")
    assert cleaned.get_columns() == ["Name", "Age"]


def test_missing_column_error(sample_cleaner):
    with pytest.raises(ValueError):
        sample_cleaner.drop_columns("Height")


def test_invalid_dataset():
    cleaner = DataCleaner(Dataset("not a dataframe"))
    with pytest.raises(TypeError):
        cleaner.drop_missing()