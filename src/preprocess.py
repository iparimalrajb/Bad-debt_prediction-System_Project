import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer


def preprocess_input(df: pd.DataFrame, feature_columns: list) -> pd.DataFrame:
    """
    Apply inference-time preprocessing:
    - Drop non-model columns
    - Handle missing values
    - Encode categorical variables
    - Align features with training schema
    """

    df = df.copy()

    drop_cols = ["Customer ID", "Target"]
    df.drop(columns=[c for c in drop_cols if c in df.columns], inplace=True)

    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns.tolist()
    categorical_cols = df.select_dtypes(include=["object"]).columns.tolist()

    if numeric_cols:
        num_imputer = SimpleImputer(strategy="median")
        df[numeric_cols] = num_imputer.fit_transform(df[numeric_cols])

    if categorical_cols:
        cat_imputer = SimpleImputer(strategy="most_frequent")
        df[categorical_cols] = cat_imputer.fit_transform(df[categorical_cols])

    df_encoded = pd.get_dummies(df, columns=categorical_cols, drop_first=True)

    for col in feature_columns:
        if col not in df_encoded.columns:
            df_encoded[col] = 0

    df_encoded = df_encoded[feature_columns]

    return df_encoded