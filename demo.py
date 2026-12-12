from DataJanitor import Dataset, Cleaner, Analyzer, Filterer, CSVExporter

dataset = Dataset("data/students.csv")
print(dataset.preview())

cleaner = Cleaner(dataset)
print("Cleaning report:", cleaner.clean(remove_duplicates=True))

analyzer = Analyzer(dataset)
print("Mean grade:", analyzer.mean("Grade"))
print(analyzer.value_counts("Course"))

filtered = Filterer(dataset).filter_by("Grade", ">=", 85)
CSVExporter().export(filtered, "high_grades.csv")
print("Exported filtered data to high_grades.csv")
