import pandas as pd
import pytest
from DataJanitor import Dataset

@pytest.fixture
def sample_dataset():
    return Dataset(pd.DataFrame({
        "Name": [" Ana ", "Ben", "Ben", None],
        "Grade": [90, 80, 80, 70],
        "Course": ["DS", "IT", "IT", "DS"],
    }))
