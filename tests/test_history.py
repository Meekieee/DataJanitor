from DataJanitor import DataCleaner, DatasetHistory

def test_history_versions_rollback_and_cell_history(sample_dataset):
    history = DatasetHistory(sample_dataset)
    cleaned = DataCleaner(sample_dataset).remove_duplicates()
    history.save_version(cleaned, "deduplicated")
    assert len(history.list_versions()) == 2
    assert history.cell_history(0, "Grade")["value"].iloc[1] == 90
    assert history.rollback(1) == 3
    assert len(history.get_version(1)) == 4

def test_cell_history_detects_edits(sample_dataset):
    history = DatasetHistory(sample_dataset)
    changed = sample_dataset.get_data()
    changed.loc[0, "Grade"] = 99
    history.save_version(changed, "updated grade")
    assert history.cell_history(0, "Grade")["changed"].tolist() == [False, True]
