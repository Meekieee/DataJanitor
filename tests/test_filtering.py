from DataJanitor import BaseProcessor, Filter

def test_filter_inheritance_and_comparison(sample_dataset):
    filterer = Filter(sample_dataset)
    assert isinstance(filterer, BaseProcessor)
    assert len(filterer.filter_by_condition("Grade", ">=", 80)) == 3

def test_filter_between_and_contains(sample_dataset):
    assert len(Filter(sample_dataset).filter_between("Grade", 80, 90)) == 3
    assert len(Filter(sample_dataset).filter_contains("Course", "dS")) == 2

def test_filter_missing_rows(sample_dataset):
    assert len(Filter(sample_dataset).filter_null("Name")) == 1
    assert len(Filter(sample_dataset).filter_not_null("Name")) == 3
