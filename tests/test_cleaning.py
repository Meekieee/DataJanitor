import pandas as pd
from DataJanitor import DataCleaner, Dataset

def test_cleaning_is_non_destructive(sample_dataset):
    cleaned = DataCleaner(sample_dataset).trim_strings()
    assert cleaned["Name"].iloc[0] == "Ana"
    assert sample_dataset["Name"].iloc[0] == " Ana "

def test_remove_duplicates(sample_dataset):
    assert len(DataCleaner(sample_dataset).remove_duplicates()) == 3

def test_drop_and_fill_missing():
    data = Dataset(pd.DataFrame({"x": [1, None, 3], "y": [None, "b", "c"]}))
    cleaner = DataCleaner(data)
    assert len(cleaner.drop_missing(how="any")) == 1
    filled = cleaner.fill_missing("unknown")
    assert filled["x"].iloc[1] == "unknown"

def test_impute_mean_and_mode():
    data = Dataset(pd.DataFrame({"score": [10.0, None, 20.0], "team": ["A", None, "A"]}))
    cleaner = DataCleaner(data)
    assert cleaner.impute_column("score", "mean")["score"].iloc[1] == 15
    assert cleaner.impute_column("team", "mode")["team"].iloc[1] == "A"

def test_standardize_column_names():
    data = Dataset(pd.DataFrame({"Student Name": ["A"], "Final Grade": [90]}))
    assert DataCleaner(data).clean_column_names().get_columns() == ["student_name", "final_grade"]


def test_cleaning_handles_empty_dataset(sample_dataset):
    import pandas as pd
    from DataJanitor import Dataset, DataCleaner
    empty = Dataset(pd.DataFrame(columns=["name", "score"]))
    deduplicated = DataCleaner(empty).remove_duplicates()
    cleaned = DataCleaner(deduplicated).trim_strings()
    assert cleaned.get_shape() == (0, 2)
