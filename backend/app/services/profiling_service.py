
import sqlite3
from pathlib import Path

import pandas as pd

from app.core.database import get_connection


BASE_DIR = Path(__file__).resolve().parents[2]
DATASET_DIR = BASE_DIR / "storage" / "datasets"


def to_python(value):
    """Convert Pandas and NumPy values into JSON-compatible values."""

    if pd.isna(value):
        return None

    if hasattr(value, "item"):
        value = value.item()

    if hasattr(value, "isoformat"):
        return value.isoformat()

    if isinstance(value, (str, int, float, bool)):
        return value

    return str(value)


def generate_profile(dataset_id):

    connection = get_connection()

    try:
        dataset = connection.execute(
            """
            SELECT *
            FROM datasets
            WHERE dataset_id = ?
            """,
            (dataset_id,)
        ).fetchone()

    finally:
        connection.close()

    if dataset is None:
        return None

    file_path = DATASET_DIR / dataset["stored_filename"]

    if not file_path.is_file():
        raise RuntimeError("Dataset file is missing from storage.")

    if dataset["file_format"] == "CSV":
        df = pd.read_csv(file_path)
    else:
        df = pd.read_excel(file_path, engine="openpyxl")

    total_rows = len(df)
    total_columns = len(df.columns)

    # General dataset information
    dataset_summary = {
        "total_rows": total_rows,
        "total_columns": total_columns,
        "duplicate_rows": int(df.duplicated().sum()),
        "total_missing_values": int(df.isna().sum().sum())
    }

    column_profiles = []

    # Analyse each column
    for column in df.columns:

        series = df[column]

        missing_count = int(series.isna().sum())
        unique_count = int(series.nunique())

        if total_rows > 0:
            missing_percentage = round(
                (missing_count / total_rows) * 100, 2
            )
        else:
            missing_percentage = 0

        column_profile = {
            "column_name": str(column),
            "data_type": str(series.dtype),
            "missing_values": missing_count,
            "missing_percentage": missing_percentage,
            "unique_values": unique_count,
            "sample_values": [
                to_python(value)
                for value in series.dropna().head(5).tolist()
            ]
        }

        # Numerical column analysis
        if pd.api.types.is_numeric_dtype(series):

            numeric_data = series.dropna()

            if len(numeric_data) > 0:

                column_profile["statistics"] = {
                    "count": int(numeric_data.count()),
                    "mean": to_python(numeric_data.mean()),
                    "median": to_python(numeric_data.median()),
                    "standard_deviation": to_python(numeric_data.std()),
                    "minimum": to_python(numeric_data.min()),
                    "maximum": to_python(numeric_data.max())
                }

            else:
                column_profile["statistics"] = None

            column_profile["column_category"] = "numerical"

        # Categorical and other column analysis
        else:

            top_values = series.dropna().value_counts().head(10)

            column_profile["top_values"] = [
                {
                    "value": to_python(value),
                    "count": int(count)
                }
                for value, count in top_values.items()
            ]

            column_profile["column_category"] = "categorical"

        column_profiles.append(column_profile)

    return {
        "dataset_id": dataset_id,
        "filename": dataset["filename"],
        "dataset_summary": dataset_summary,
        "column_profiles": column_profiles
    }
