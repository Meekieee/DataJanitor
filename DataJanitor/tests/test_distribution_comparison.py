from DataJanitor import DatasetHistory, compare_versions, compare_distributions

def test_compare_versions(sample):
    history = DatasetHistory(sample)
    reduced = sample.get_data().iloc[:3].copy()
    history.save_version(reduced, "removed one row")
    result = compare_versions(history, 1, 2)
    assert len(result["rows_removed"]) == 1
    assert result["first_shape"] == (4, 3)
    assert result["second_shape"] == (3, 3)

def test_compare_distributions(sample):
    history = DatasetHistory(sample)
    changed = sample.get_data()
    changed.loc[0, "Grade"] = 100
    history.save_version(changed, "updated grade")
    result = compare_distributions(history, "Grade", 1, 2)
    assert "v1" in result.columns and "v2" in result.columns
    assert result.loc["mean", "v1"] != result.loc["mean", "v2"]
