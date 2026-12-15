from DataJanitor import DatasetHistory, compare_distributions, compare_versions

def test_compare_versions_and_numeric_distribution(sample_dataset):
    history = DatasetHistory(sample_dataset)
    changed = sample_dataset.get_data().iloc[:3].copy()
    history.save_version(changed, "removed one row")
    result = compare_versions(history, 1, 2)
    assert len(result["rows_removed"]) == 1
    distribution = compare_distributions(history, "Grade", 1, 2)
    assert "v1" in distribution.columns
    assert "mean" in distribution.index

def test_compare_categorical_distribution(sample_dataset):
    history = DatasetHistory(sample_dataset)
    distribution = compare_distributions(history, "Course", 1, 1)
    assert "value_counts" in distribution.index
