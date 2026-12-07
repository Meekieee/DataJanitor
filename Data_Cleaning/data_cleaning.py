import pandas as pd


class DataCleaner:


    def __init__(self, dataset):
        self._dataset = dataset

    def _get_data(self):
        if hasattr(self._dataset, "get_data"):
            data = self._dataset.get_data()
        else:
            data = self._dataset

        if not isinstance(data, pd.DataFrame):
            raise TypeError("Dataset must provide a pandas DataFrame.")

        return data.copy()

    def _wrap_result(self, df):
        if hasattr(self._dataset, "get_data"):
            filepath = getattr(self._dataset, "_filepath", None)
            return type(self._dataset)(df, filepath=filepath)
        return df

    def _validate_columns(self, df, columns):
        if columns is None:
            return
        if isinstance(columns, str):
            columns = [columns]
        missing = [col for col in columns if col not in df.columns]
        if missing:
            raise ValueError(f"Column(s) do not exist: {missing}")

    def drop_missing(self, columns=None, how="any"):
        df = self._get_data()
        if columns is not None:
            cols = [columns] if isinstance(columns, str) else list(columns)
            self._validate_columns(df, cols)
        else:
            cols = None

        cleaned = df.dropna(subset=cols, how=how).reset_index(drop=True)
        return self._wrap_result(cleaned)

    def fill_missing(self, value, columns=None):
        df = self._get_data()

        if isinstance(value, dict):
            self._validate_columns(df, list(value.keys()))
            cleaned = df.fillna(value)
        elif columns is not None:
            cols = [columns] if isinstance(columns, str) else list(columns)
            self._validate_columns(df, cols)
            cleaned = df
            for col in cols:
                cleaned[col] = cleaned[col].fillna(value)
        else:
            cleaned = df.fillna(value)

        return self._wrap_result(cleaned)

    def impute_column(self, column, strategy="mean"):
        df = self._get_data()
        self._validate_columns(df, column)

        if strategy == "mean":
            if not pd.api.types.is_numeric_dtype(df[column]):
                raise TypeError(f"Column '{column}' must be numeric for 'mean' imputation.")
            fill_value = df[column].mean()
        elif strategy == "median":
            if not pd.api.types.is_numeric_dtype(df[column]):
                raise TypeError(f"Column '{column}' must be numeric for 'median' imputation.")
            fill_value = df[column].median()
        elif strategy == "mode":
            mode_vals = df[column].mode(dropna=True)
            if mode_vals.empty:
                return self._wrap_result(df)
            fill_value = mode_vals.iloc[0]
        else:
            raise ValueError("Strategy must be 'mean', 'median', or 'mode'.")

        df[column] = df[column].fillna(fill_value)
        return self._wrap_result(df)

    def remove_duplicates(self, subset=None, keep="first"):
        df = self._get_data()
        if subset is not None:
            cols = [subset] if isinstance(subset, str) else list(subset)
            self._validate_columns(df, cols)
        else:
            cols = None

        cleaned = df.drop_duplicates(subset=cols, keep=keep).reset_index(drop=True)
        return self._wrap_result(cleaned)

    def standardize_column_names(self, case="lower", strip=True, replace_spaces_with="_"):
        df = self._get_data()
        updated_names = []

        for col in df.columns:
            name = str(col)
            if strip:
                name = name.strip()
            if replace_spaces_with is not None:
                words = name.split()
                name = replace_spaces_with.join(words)
            if case == "lower":
                name = name.lower()
            elif case == "upper":
                name = name.upper()
            elif case is not None:
                raise ValueError("Case must be 'lower', 'upper', or None.")
            updated_names.append(name)

        df.columns = updated_names
        return self._wrap_result(df)

    def trim_strings(self, columns=None):
        df = self._get_data()
        if columns is not None:
            cols = [columns] if isinstance(columns, str) else list(columns)
            self._validate_columns(df, cols)
        else:
            cols = df.columns.tolist()

        for col in cols:
            if pd.api.types.is_string_dtype(df[col]) or df[col].dtype == object:
                df[col] = df[col].apply(lambda val: val.strip() if isinstance(val, str) else val)

        return self._wrap_result(df)

    def convert_type(self, column, dtype, errors="raise"):
        df = self._get_data()
        self._validate_columns(df, column)
        df[column] = df[column].astype(dtype, errors=errors)
        return self._wrap_result(df)

    def drop_columns(self, columns):
        df = self._get_data()
        cols = [columns] if isinstance(columns, str) else list(columns)
        self._validate_columns(df, cols)
        cleaned = df.drop(columns=cols)
        return self._wrap_result(cleaned)