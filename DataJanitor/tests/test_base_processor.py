from DataJanitor import BaseProcessor, DataCleaner, Filter

def test_processors_inherit_from_base(sample):
    assert isinstance(DataCleaner(sample), BaseProcessor)
    assert isinstance(Filter(sample), BaseProcessor)
