import pandas as pd
import pytest
from DataJanitor import (
    Dataset, DataCleaner, Analyzer, Filter, DataExporter,
    DatasetHistory, DataQualityReport, BaseProcessor
)


@pytest.fixture
def sample():
    return Dataset(pd.DataFrame({
        "Name": [" Ana ", "Ben", "Ben", None],
        "Grade": [90, 80, 80, 70],
        "Course": ["DS", "IT", "IT", "DS"]
    }))


def test_dataset_basics(sample):
    assert len(sample) == 4
    assert sample.get_shape() == (4, 3)
    assert sample.preview(2).shape[0] == 2
    assert "Dataset" in repr(sample)
    assert sample["Grade"].tolist() == [90, 80, 80, 70]


def test_dataset_equality(sample):
    assert sample == Dataset(sample.get_data())


def test_cleaner_inheritance_and_process(sample):
    cleaner = DataCleaner(sample)
    assert isinstance(cleaner, BaseProcessor)
    assert len(cleaner.process()) == 3


def test_cleaning_non_destructive(sample):
    cleaned = DataCleaner(sample).trim_strings()
    assert cleaned["Name"].iloc[0] == "Ana"
    assert sample["Name"].iloc[0] == " Ana "


def test_analysis(sample):
    analyzer = Analyzer(sample)
    assert analyzer.mean("Grade") == 80
    assert analyzer.median("Grade") == 80
    assert analyzer.min_value("Grade") == 70
    assert analyzer.max_value("Grade") == 90
    assert analyzer.value_counts("Course") == {"DS": 2, "IT": 2}


def test_filter_inheritance_and_comparison(sample):
    filterer = Filter(sample)
    assert isinstance(filterer, BaseProcessor)
    assert len(filterer.filter_by_condition("Grade", ">=", 80)) == 3


def test_filter_between(sample):
    assert len(Filter(sample).filter_between("Grade", 80, 90)) == 3


def test_export_csv(sample, tmp_path):
    path = DataExporter(sample).export_csv(tmp_path / "out.csv")
    assert path.exists()
    assert len(pd.read_csv(path)) == 4


def test_history_and_rollback(sample):
    history = DatasetHistory(sample)
    cleaned = DataCleaner(sample).remove_duplicates()
    history.save_version(cleaned, "deduplicated")
    assert len(history.list_versions()) == 2
    # The first row remains traceable even though string whitespace was trimmed.
    assert history.cell_history(0, "Grade")["value"].iloc[1] == 90
    new_version = history.rollback(1)
    assert new_version == 3
    assert len(history.get_version(1)) == 4


def test_cell_history(sample):
    history = DatasetHistory(sample)
    changed = sample.get_data()
    changed.loc[0, "Grade"] = 99
    history.save_version(changed, "updated grade")
    result = history.cell_history(0, "Grade")
    assert result["changed"].tolist() == [False, True]
    assert result["value"].tolist() == [90, 99]


def test_quality_report(sample):
    report = DataQualityReport(sample)
    assert report.duplicate_count() == 1
    assert "missing_values" in report.generate()


def test_invalid_inputs(sample):
    with pytest.raises(ValueError):
        sample.preview(-1)
    with pytest.raises(ValueError):
        Analyzer(sample).mean("missing")
    with pytest.raises(TypeError):
        Analyzer(sample).mean("Name")
