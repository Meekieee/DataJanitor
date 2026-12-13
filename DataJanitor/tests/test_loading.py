def test_dataset_basics(sample):
    assert len(sample) == 4
    assert sample.get_shape() == (4, 3)
    assert sample.preview(2).shape[0] == 2
    assert "Dataset" in repr(sample)
    assert sample["Grade"].tolist() == [90, 80, 80, 70]

def test_dataset_equality(sample):
    from DataJanitor import Dataset
    assert sample == Dataset(sample.get_data())

def test_invalid_preview_size(sample):
    import pytest
    with pytest.raises(ValueError):
        sample.preview(-1)
