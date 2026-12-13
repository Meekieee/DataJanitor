import pandas as pd
from DataJanitor import DataExporter

def test_export_csv(sample, tmp_path):
    path = DataExporter(sample).export_csv(tmp_path / "out.csv")
    assert path.exists()
    assert len(pd.read_csv(path)) == 4
