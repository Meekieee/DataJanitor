"""End-to-end demonstration of the DataJanitor package."""
from pathlib import Path
from DataJanitor import (
    Dataset, DataCleaner, Analyzer, Filter, DataExporter,
    DatasetHistory, compare_versions, compare_distributions,
)


def main():
    """Run the package demonstration."""
    data_path = Path(__file__).parent / "data" / "students.csv"
    output_dir = Path(__file__).parent / "demo_output"
    dataset = Dataset.load_csv(data_path)

    print("\n=== 1. DATASET INSPECTION ===")
    print(dataset)
    print(dataset.preview())
    print("Shape:", dataset.get_shape())
    print("Columns:", dataset.get_columns())

    print("\n=== 2. CLEANING ===")
    cleaner = DataCleaner(dataset)
    cleaned = cleaner.clean(remove_duplicates=True, trim_strings=True)
    print(cleaned.preview())
    print("Rows before/after:", len(dataset), len(cleaned))

    print("\n=== 3. ANALYSIS ===")
    analyzer = Analyzer(cleaned)
    if "Grade" in cleaned.get_columns():
        print("Mean grade:", analyzer.mean("Grade"))
        print("Median grade:", analyzer.median("Grade"))
        print("Grade standard deviation:", analyzer.standard_deviation("Grade"))
    if "Course" in cleaned.get_columns():
        print("Course counts:", analyzer.value_counts("Course"))

    print("\n=== 4. FILTERING ===")
    filtered = Filter(cleaned).filter_by_condition("Grade", ">=", 85)
    print(filtered.preview())

    print("\n=== 5. EXPORTING ===")
    output_dir.mkdir(exist_ok=True)
    csv_path = DataExporter(filtered).export_csv(output_dir / "high_grades.csv")
    json_path = DataExporter(cleaned).export_json(output_dir / "cleaned_students.json")
    print("Created:", csv_path)
    print("Created:", json_path)

    print("\n=== 6. VERSION HISTORY ===")
    history = DatasetHistory(dataset)
    history.save_version(cleaned, "Trimmed strings and removed duplicates")
    print(history.list_versions())
    if "Grade" in cleaned.get_columns():
        print(history.cell_history(0, "Grade"))
        print("Version comparison:", compare_versions(history, 1, 2))
        print("Grade distribution comparison:")
        print(compare_distributions(history, "Grade", 1, 2))

    print("\nDataJanitor demonstration completed.")


if __name__ == "__main__":
    main()
