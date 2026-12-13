from DataJanitor import Filter

def test_filter_by_condition(sample):
    assert len(Filter(sample).filter_by_condition("Grade", ">=", 80)) == 3

def test_filter_between(sample):
    assert len(Filter(sample).filter_between("Grade", 80, 90)) == 3
