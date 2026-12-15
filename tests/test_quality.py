from DataJanitor import DataQualityReport

def test_quality_report(sample_dataset):
    report = DataQualityReport(sample_dataset)
    assert report.duplicate_count() == 1
    assert "missing_values" in report.generate()
    assert report.missing_values().loc[0, "missing"] == 1


def test_quality_report_measures_whitespace_and_completeness(sample_dataset):
    report = DataQualityReport(sample_dataset)
    assert report.whitespace_count() == 1
    assert report.completeness() == 91.67


def test_quality_report_compares_before_and_after(sample_dataset):
    from DataJanitor import DataCleaner

    before = DataQualityReport(sample_dataset)
    trimmed = DataCleaner(sample_dataset).trim_strings()
    cleaned = DataCleaner(trimmed).remove_duplicates()
    after = DataQualityReport(cleaned)
    result = before.compare(after)

    assert result["issues"]["duplicate_rows"]["before"] == 1
    assert result["issues"]["duplicate_rows"]["after"] == 0
    assert result["issues"]["whitespace_cells"]["reduced_by"] == 1


def test_quality_report_rejects_wrong_comparison_type(sample_dataset):
    import pytest
    with pytest.raises(TypeError):
        DataQualityReport(sample_dataset).compare(sample_dataset)


def test_quality_report_short_alias():
    from DataJanitor import QualityReport, DataQualityReport
    assert QualityReport is DataQualityReport
