from DataJanitor import DatasetHistory

def test_cell_history_tracks_changes(sample):
    history = DatasetHistory(sample)
    changed = sample.get_data()
    changed.loc[0, "Grade"] = 99
    history.save_version(changed, "updated grade")
    result = history.cell_history(0, "Grade")
    assert result["changed"].tolist() == [False, True]
    assert result["value"].tolist() == [90, 99]
