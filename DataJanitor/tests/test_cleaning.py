from DataJanitor import DataCleaner

def test_cleaner_removes_duplicates(sample):
    cleaned = DataCleaner(sample).remove_duplicates()
    assert len(cleaned) == 3

def test_cleaning_non_destructive(sample):
    cleaned = DataCleaner(sample).trim_strings()
    assert cleaned["Name"].iloc[0] == "Ana"
    assert sample["Name"].iloc[0] == " Ana "
