
"""
DataJanitor - Package Demonstration

This script demonstrates the different modules of DataJanitor:
Dataset, DataCleaner, Analyzer, Filter, and DataExporter.
"""

from DataJanitor import Dataset, DataCleaner, Analyzer, Filter, DataExporter

def demo_dataset():
    print("\n" + "=" * 50)
    print("1. DATASET LOADING AND INSPECTION")
    print("=" * 50)
    
    dataset = Dataset.load_csv("data/students.csv")

    print("\nDataset Preview:")
    print(dataset.preview())

    print("\nDataset Information:")
    print("Shape:", dataset.get_shape())
    print("Columns:", dataset.get_columns())

    return dataset


def demo_cleaning(dataset):
    print("\n" + "=" * 50)
    print("2. DATA CLEANING")
    print("=" * 50)

    cleaner = DataCleaner(dataset)

    report = cleaner.clean(remove_duplicates=True)

    print("\nCleaning Report:")
    print(report)

    print("\nDataset After Cleaning:")
    print(dataset.preview())


def demo_analysis(dataset):
    print("\n" + "=" * 50)
    print("3. STATISTICAL ANALYSIS")
    print("=" * 50)

    analyzer = Analyzer(dataset)

    print("\nDataset Summary:")
    print(analyzer.summarize())

    print("\nGrade Analysis:")
    print("Mean:", analyzer.mean("Grade"))
    print("Median:", analyzer.median("Grade"))
    print("Minimum:", analyzer.min_value("Grade"))
    print("Maximum:", analyzer.max_value("Grade"))


def demo_categorical_analysis(dataset):
    print("\n" + "=" * 50)
    print("4. CATEGORICAL ANALYSIS")
    print("=" * 50)

    analyzer = Analyzer(dataset)

    print("\nCourse Frequency:")
    print(analyzer.value_counts("Course"))

    print("\nUnique Courses:")
    print(analyzer.unique_values("Course"))


def demo_filtering(dataset):
    print("\n" + "=" * 50)
    print("5. DATA FILTERING")
    print("=" * 50)

    filterer = Filter(dataset)

    filtered = filterer.filter_by("Grade", ">=", 85)

    print("\nStudents with grades of 85 or higher:")
    print(filtered)


def demo_exporting(dataset):
    print("\n" + "=" * 50)
    print("6. DATA EXPORTING")
    print("=" * 50)

    filterer = Filter(dataset)
    filtered = filterer.filter_by("Grade", ">=", 85)

    exporter = DataExporter()

    exporter.export(filtered, "high_grades.csv")

    print("\nSuccessfully exported filtered data!")
    print("Output file: high_grades.csv")


def main():
    print("=" * 50)
    print("       DATAJANITOR PACKAGE DEMONSTRATION")
    print("=" * 50)

    dataset = demo_dataset()

    demo_cleaning(dataset)
    demo_analysis(dataset)
    demo_categorical_analysis(dataset)
    demo_filtering(dataset)
    demo_exporting(dataset)

    print("\n" + "=" * 50)
    print("       DEMONSTRATION COMPLETED!")
    print("=" * 50)


if __name__ == "__main__":
    main()
