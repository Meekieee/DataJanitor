import csv
import json
from DataJanitor import DataExporter


def test_export_csv_and_json(sample_dataset, tmp_path):
    csv_path = DataExporter(sample_dataset).export_csv(tmp_path / "out.csv")
    json_path = DataExporter(sample_dataset).export_json(tmp_path / "out.json")
    with csv_path.open(encoding="utf-8", newline="") as file:
        assert len(list(csv.DictReader(file))) == 4
    assert len(json.loads(json_path.read_text(encoding="utf-8"))) == 4
