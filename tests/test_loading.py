import pytest
from DataJanitor import Dataset

def test_dataset_basics(sample_dataset):
    assert len(sample_dataset) == 4
    assert sample_dataset.get_shape() == (4, 3)
    assert sample_dataset.preview(2).shape[0] == 2
    assert "Dataset" in repr(sample_dataset)
    assert sample_dataset["Grade"].tolist() == [90, 80, 80, 70]

def test_dataset_equality(sample_dataset):
    assert sample_dataset == Dataset(sample_dataset.get_data())

def test_dataset_copy_protects_internal_data(sample_dataset):
    returned = sample_dataset.get_data()
    returned.loc[0, "Grade"] = 1
    assert sample_dataset["Grade"].iloc[0] == 90

def test_preview_rejects_invalid_count(sample_dataset):
    with pytest.raises(ValueError):
        sample_dataset.preview(-1)

def test_load_csv(tmp_path):
    path = tmp_path / "input.csv"
    path.write_text("name,score\nA,10\nB,20\n", encoding="utf-8")
    loaded = Dataset.load_csv(path)
    assert loaded.get_columns() == ["name", "score"]
    assert loaded.get_shape() == (2, 2)

def test_load_csv_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        Dataset.load_csv(tmp_path / "missing.csv")

def test_load_csv_handles_quoted_commas_and_unicode(tmp_path):
    path = tmp_path / "international.csv"
    path.write_text('name,city\n"Doe, Jane",München\n', encoding="utf-8")
    loaded = Dataset.load_csv(path)
    assert loaded["name"].iloc[0] == "Doe, Jane"
    assert loaded["city"].iloc[0] == "München"


def test_load_csv_headers_only(tmp_path):
    path = tmp_path / "headers.csv"
    path.write_text("name,score\n", encoding="utf-8")
    loaded = Dataset.load_csv(path)
    assert loaded.get_shape() == (0, 2)


def test_load_csv_empty_file_rejected(tmp_path):
    path = tmp_path / "empty.csv"
    path.write_text("", encoding="utf-8")
    with pytest.raises(ValueError, match="no data"):
        Dataset.load_csv(path)
