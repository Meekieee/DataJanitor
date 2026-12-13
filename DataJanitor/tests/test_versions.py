from DataJanitor import DatasetHistory, DataCleaner

def test_save_list_and_rollback_versions(sample):
    history = DatasetHistory(sample)
    cleaned = DataCleaner(sample).remove_duplicates()
    history.save_version(cleaned, "deduplicated")
    assert len(history.list_versions()) == 2
    new_version = history.rollback(1)
    assert new_version == 3
    assert len(history.get_version(1)) == 4
