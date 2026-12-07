class Filter:
    def __init__(self, dataset):
        self.dataset = dataset

    def filter_by_column(self, column, value):
        """Filters the values inside specific column."""

        if column not in self.dataset.columns:
            raise ValueError(f"Column '{column}' does not exist.")

        return self.dataset[self.dataset[column] == value]

    def filter_null(self, column=None):
        """Remove the missing data where the specified column contains null values."""
        
        if column is not None:
            if column not in self.dataset.columns:
                raise ValueError(f"Column '{column}' does not exist.")

            return self.dataset[self.dataset[column].isnull()]

        return self.dataset[self.dataset.isnull().any(axis=1)]

    def filter_not_null(self, column=None):
        """Keep only rows where the specified column has a non-null value."""

        if column is not None:
            if column not in self.dataset.columns:
                raise ValueError(f"Column '{column}' does not exist.")

            return self.dataset[self.dataset[column].notnull()]

        return self.dataset[self.dataset.notnull().all(axis=1)]
