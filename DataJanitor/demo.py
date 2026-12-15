import argparse
from pathlib import Path

from . import (Dataset, DataCleaner, Analyzer, Filter, DataExporter,
    DatasetHistory, DataQualityReport, compare_distributions,)

def run_demo(input_path, output_dir):
    """Run inspection, quality reporting, cleaning, analysis, and export."""
    dataset = Dataset.load_csv(input_path)
    output_dir = Path(output_dir)

    print("\n=== 1. DATASET INSPECTION ===")
    print(dataset)
    print(dataset.preview().to_string(index=False))
    print("Shape:", dataset.get_shape())
    print("Columns:", dataset.get_columns())

    print("\n=== 2. QUALITY REPORT: BEFORE CLEANING ===")
    before = DataQualityReport(dataset)
    before_report = before.generate()
    print("Completeness:", f"{before_report['completeness_percent']}%")
    print("Duplicate rows:", before_report["duplicate_rows"])
    print("Missing values:")
    print(before_report["missing_values"].to_string(index=False))
    print("Whitespace issues:", before_report["whitespace_cells"])

    print("\n=== 3. CLEANING ===")
    cleaner = DataCleaner(dataset)
    trimmed = cleaner.trim_strings()
    cleaned = DataCleaner(trimmed).remove_duplicates()
    print(cleaned.preview().to_string(index=False))
    print("Rows before/after:", len(dataset), "/", len(cleaned))

    print("\n=== 4. QUALITY REPORT: AFTER CLEANING ===")
    after = DataQualityReport(cleaned)
    after_report = after.generate()
    print("Completeness:", f"{after_report['completeness_percent']}%")
    print("Duplicate rows:", after_report["duplicate_rows"])
    print("Missing values:")
    print(after_report["missing_values"].to_string(index=False))
    print("Whitespace issues:", after_report["whitespace_cells"])
    comparison = before.compare(after)
    print("\nBefore-and-after comparison:")
    for issue, values in comparison["issues"].items():
        print(f"{issue}: {values['before']} -> {values['after']} (reduced by {values['reduced_by']})")
    print("Completeness change:", f"{comparison['completeness_change']:+.2f}%")

    print("\n=== 5. ANALYSIS ===")
    analyzer = Analyzer(cleaned)
    summary = analyzer.summarize()
    print("Column summary:", summary)
    numeric_columns = [
        name for name, details in summary.items()
        if "mean" in details and details["count"] > 0
    ]
    if numeric_columns:
        selected = numeric_columns[0]
        print(f"Mean of {selected}:", analyzer.mean(selected))
        print(f"Median of {selected}:", analyzer.median(selected))
    else:
        print("No numeric columns detected; numeric statistics were skipped.")

    print("\n=== 6. FILTERING ===")
    if numeric_columns:
        selected = numeric_columns[0]
        threshold = analyzer.median(selected)
        filtered = Filter(cleaned).filter_by_condition(selected, ">=", threshold)
        print(f"Rows where {selected} >= median ({threshold}):")
        print(filtered.preview().to_string(index=False))
    else:
        filtered = cleaned
        print("No numeric column available; using the cleaned dataset for export.")

    print("\n=== 7. EXPORTING ===")
    output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = DataExporter(filtered).export_csv(output_dir / "filtered_data.csv")
    json_path = DataExporter(cleaned).export_json(output_dir / "cleaned_data.json")
    print("Created:", csv_path.resolve())
    print("Created:", json_path.resolve())

    print("\n=== 8. VERSION HISTORY AND DISTRIBUTION COMPARISON ===")
    history = DatasetHistory(dataset)
    history.save_version(cleaned, "Trimmed text and removed duplicate rows")
    print(history.list_versions().to_string(index=False))
    if numeric_columns:
        selected = numeric_columns[0]
        print(f"Distribution comparison for {selected}:")
        print(compare_distributions(history, selected, 1, 2))
    print("\nDataJanitor demonstration completed successfully.")

def main(argv=None):
    """Parse command-line arguments and run the demonstration."""
    parser = argparse.ArgumentParser(description="Demonstrate DataJanitor on a CSV dataset.")
    parser.add_argument(
        "csv_path", nargs="?",
        help="Path to a CSV file. Defaults to the sample dataset bundled with DataJanitor.",
    )
    parser.add_argument(
        "--output-dir", default="demo_output",
        help="Directory for exported demonstration files (default: demo_output).",
    )
    args = parser.parse_args(argv)
    input_path = args.csv_path or (Path(__file__).parent / "data" / "students.csv")
    try:
        run_demo(input_path, args.output_dir)
    except (FileNotFoundError, ValueError, TypeError) as exc:
        parser.error(str(exc))

if __name__ == "__main__":
    main()
