
import pandas as pd
import pytest

from Data_Cleaning.data_loading import Dataset

@pytest.fixture
def sample_dataset():
    data = pd.DataFrame({
        "Name": ["Michael", "James", "Claire"],
        "Age": [20, 21, 19],
        "Score": [95, 88, 92]
    })

    return Dataset(data)


def test_dataset_initialization(sample_dataset):
    assert isinstance(sample_dataset.get_data(), pd.DataFrame)


def test_preview(sample_dataset):
    result = sample_dataset.preview(2)

    assert len(result) == 2

def test_get_columns(sample_dataset):
    assert sample_dataset.get_columns() == ["Name", "Age", "Score"]

def test_get_shape(sample_dataset):
    assert sample_dataset.get_shape() == (3, 3)

def test_get_info(sample_dataset):
    result = sample_dataset.get_info()

    assert isinstance(result, str)
    assert "Name" in result
    assert "Age" in result


def test_get_data(sample_dataset):
    result = sample_dataset.get_data()

    assert isinstance(result, pd.DataFrame)
    assert len(result) == 3


def test_dataset_length(sample_dataset):
    assert len(sample_dataset) == 3


def test_dataset_repr(sample_dataset):
    assert repr(sample_dataset) == "Dataset(rows=3, columns=3)"

def test_getitem(sample_dataset):
    assert sample_dataset["Name"].tolist() == ["Michael", "James", "Claire"]

def test_load_csv(tmp_path):
    file_path = tmp_path / "students.csv"

    data = pd.DataFrame({
        "Name": ["Michael", "James"],
        "Score": [95, 88]
    })

    data.to_csv(file_path, index=False)

    dataset = Dataset.load_csv(file_path)

    assert isinstance(dataset, Dataset)
    assert dataset.get_shape() == (2, 2)


def test_load_csv_missing_file(tmp_path):
    file_path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        Dataset.load_csv(file_path)

def test_initialization_with_non_dataframe():
    dataset = Dataset("not a dataframe")
    assert dataset.get_data() == "not a dataframe"

def test_invalid_preview(sample_dataset):
    with pytest.raises(ValueError):
        sample_dataset.preview(-1)

def test_missing_column(sample_dataset):
    with pytest.raises(KeyError):
        sample_dataset["InvalidColumn"]
