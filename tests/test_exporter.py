
import pandas as pd
import os
import json

from DataJanitor.exporter import DataExporter

def test_export_csv():
    data = pd.DataFrame({
        "Name": ["Jeryl", "Amil", "Ralph"],
        "Age": [20, 21, 22],
        "Grade": [90, 95, 88]
    })

    exporter = DataExporter(data)
    exporter.export_csv("test_data.csv")

    assert os.path.exists("test_data.csv")

    csv_data = pd.read_csv("test_data.csv")
    assert len(csv_data) == 3
    assert list(csv_data.columns) == ["Name", "Age", "Grade"]
    assert csv_data["Name"].tolist() == ["Jeryl", "Amil", "Ralph"]


def test_export_excel():
    data = pd.DataFrame({
        "Name": ["Jeryl", "Amil", "Ralph"],
        "Age": [20, 21, 22],
        "Grade": [90, 95, 88]
    })

    exporter = DataExporter(data)
    exporter.export_excel("test_data.xlsx")

    assert os.path.exists("test_data.xlsx")

    excel_data = pd.read_excel("test_data.xlsx")
    assert len(excel_data) == 3
    assert excel_data["Age"].tolist() == [20, 21, 22]


def test_export_json():
    data = pd.DataFrame({
        "Name": ["Jeryl", "Amil", "Ralph"],
        "Age": [20, 21, 22],
        "Grade": [90, 95, 88]
    })

    exporter = DataExporter(data)
    exporter.export_json("test_data.json")

    assert os.path.exists("test_data.json")

    with open("test_data.json", "r") as file:
        json_data = json.load(file)

    assert len(json_data) == 3
    assert json_data[0]["Name"] == "Jeryl"
    assert json_data[1]["Grade"] == 95
