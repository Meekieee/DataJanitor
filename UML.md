# DataJanitor UML (Mermaid)

```mermaid
classDiagram
    class Dataset {
        -DataFrame _data
        -str _filepath
        +load_csv(filepath)$ Dataset
        +preview(n) DataFrame
        +get_columns() list
        +get_shape() tuple
        +get_info() str
        +get_data(copy) DataFrame
        +convert_type(column,dtype,errors) Dataset
        +__len__() int
        +__repr__() str
        +__getitem__(key)
        +__eq__(other) bool
    }
    class BaseProcessor {
        <<abstract>>
        #Dataset _dataset
        +get_dataset() Dataset
        +process()* Dataset
    }
    class DataCleaner {
        +process() Dataset
        +drop_missing()
        +fill_missing()
        +impute_column()
        +remove_duplicates()
        +standardize_column_names()
        +trim_strings()
        +convert_type()
        +drop_columns()
        +clean()
    }
    class Filter {
        +process() Dataset
        +filter_by_column()
        +filter_by_condition()
        +filter_between()
        +filter_contains()
        +filter_null()
        +filter_not_null()
    }
    class Analyzer {
        -Dataset _dataset
        +mean()
        +median()
        +mode()
        +min_value()
        +max_value()
        +standard_deviation()
        +value_counts()
        +unique_values()
        +summarize()
    }
    class DataExporter {
        -DataFrame _data
        +export_csv()
        +export_excel()
        +export_json()
    }
    class DatasetHistory {
        -list _versions
        +save_version()
        +get_version()
        +list_versions()
        +rollback()
        +cell_history()
    }
    class DataQualityReport {
        -Dataset _dataset
        +missing_values()
        +duplicate_count()
        +column_summary()
        +whitespace_count()
        +completeness()
        +generate()
        +compare(other)
    }
    BaseProcessor <|-- DataCleaner
    BaseProcessor <|-- Filter
    DataCleaner --> Dataset : uses
    Filter --> Dataset : uses
    Analyzer --> Dataset : analyzes
    DataExporter --> Dataset : exports
    DatasetHistory --> Dataset : snapshots
    DataQualityReport --> Dataset : inspects
    DatasetHistory --> DataQualityReport : can compare saved snapshots
```
