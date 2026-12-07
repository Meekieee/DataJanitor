
import pandas as pd
import pytest

from Data_Cleaning.data_filtering import Filter


@pytest.fixture
def sample_filter():
    data = pd.DataFrame({
        "Name": ["Michael", "James", "Claire", "John"],
        "Age": [20, 22, None, 24],
        "Score": [85, None, 95, 90]
    })

    return Filter(data)


def test_filter_by_column(sample_filter):
    result = sample_filter.filter_by_column("Name", "Michael")

    assert len(result) == 1
    assert result.iloc[0]["Name"] == "Michael"


def test_filter_by_column_no_match(sample_filter):
    result = sample_filter.filter_by_column("Name", "Alice")

    assert result.empty


def test_filter_by_column_invalid_column(sample_filter):
    with pytest.raises(ValueError):
        sample_filter.filter_by_column("Height", 170)


def test_filter_null_by_column(sample_filter):
    result = sample_filter.filter_null("Age")

    assert len(result) == 1
    assert result.iloc[0]["Name"] == "Claire"


def test_filter_null_all_columns(sample_filter):
    result = sample_filter.filter_null()

    assert len(result) == 2
    assert set(result["Name"]) == {"James", "Claire"}


def test_filter_null_invalid_column(sample_filter):
    with pytest.raises(ValueError):
        sample_filter.filter_null("Height")


def test_filter_not_null_by_column(sample_filter):
    result = sample_filter.filter_not_null("Age")

    assert len(result) == 3
    assert result["Age"].notnull().all()


def test_filter_not_null_all_columns(sample_filter):
    result = sample_filter.filter_not_null()

    assert len(result) == 2
    assert result.notnull().all().all()


def test_filter_not_null_invalid_column(sample_filter):
    with pytest.raises(ValueError):
        sample_filter.filter_not_null("Height")
