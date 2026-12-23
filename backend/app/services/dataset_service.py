
import json
import uuid

from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from app.core.database import get_connection


BASE_DIR = Path(__file__).resolve().parents[2]

DATASET_DIR = BASE_DIR / "storage" / "datasets"

DATASET_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".csv", ".xlsx"}

MAX_FILE_SIZE = 10 * 1024 * 1024


def process_dataset(file):

    filename = Path(file.filename).name
    extension = Path(filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise ValueError("Only CSV and XLSX files are supported.")

    file_content = file.file.read()

    if not file_content:
        raise ValueError("The uploaded file is empty.")

    if len(file_content) > MAX_FILE_SIZE:
        raise ValueError("File size must not exceed 10 MB.")

    dataset_id = str(uuid.uuid4())

    saved_filename = f"{dataset_id}{extension}"

    file_path = DATASET_DIR / saved_filename

    try:

        file_path.write_bytes(file_content)

        if extension == ".csv":
            df = pd.read_csv(file_path)
        else:
            df = pd.read_excel(
                file_path,
                engine="openpyxl"
            )

        if df.empty:
            raise ValueError("The uploaded dataset contains no data.")

        if len(df.columns) == 0:
            raise ValueError("The dataset contains no columns.")

        if not all(isinstance(column, str) for column in df.columns):
            df.columns = [str(column) for column in df.columns]

        column_names = df.columns.tolist()

        data_types = {
            str(column): str(dtype)
            for column, dtype in df.dtypes.items()
        }

        uploaded_at = datetime.now(
            timezone.utc
        ).isoformat()

        connection = get_connection()

        try:

            connection.execute("""
                INSERT INTO datasets (
                    dataset_id,
                    filename,
                    stored_filename,
                    file_format,
                    rows,
                    columns,
                    column_names,
                    data_types,
                    uploaded_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                dataset_id,
                filename,
                saved_filename,
                extension.replace(".", "").upper(),
                len(df),
                len(df.columns),
                json.dumps(column_names),
                json.dumps(data_types),
                uploaded_at
            ))

            connection.commit()

        finally:
            connection.close()

        return {
            "message": "Dataset uploaded successfully.",
            "dataset_id": dataset_id,
            "filename": filename,
            "file_format": extension.replace(".", "").upper(),
            "rows": len(df),
            "columns": len(df.columns),
            "column_names": column_names,
            "data_types": data_types,
            "preview": df.head(5).fillna("").astype(str).to_dict(
                orient="records"
            )
        }

    except Exception:

        if file_path.exists():
            file_path.unlink()

        raise


def get_all_datasets():

    connection = get_connection()

    try:

        datasets = connection.execute("""
            SELECT *
            FROM datasets
            ORDER BY uploaded_at DESC
        """).fetchall()

        results = []

        for dataset in datasets:

            results.append({
                "dataset_id": dataset["dataset_id"],
                "filename": dataset["filename"],
                "file_format": dataset["file_format"],
                "rows": dataset["rows"],
                "columns": dataset["columns"],
                "uploaded_at": dataset["uploaded_at"]
            })

        return results

    finally:
        connection.close()


def get_dataset_by_id(dataset_id):

    connection = get_connection()

    try:

        dataset = connection.execute("""
            SELECT *
            FROM datasets
            WHERE dataset_id = ?
        """, (dataset_id,)).fetchone()

        if dataset is None:
            return None

        file_path = DATASET_DIR / dataset["stored_filename"]

        if not file_path.is_file():
            raise RuntimeError("Dataset file is missing from storage.")

        if dataset["file_format"] == "CSV":
            df = pd.read_csv(file_path)
        else:
            df = pd.read_excel(
                file_path,
                engine="openpyxl"
            )

        return {
            "dataset_id": dataset["dataset_id"],
            "filename": dataset["filename"],
            "file_format": dataset["file_format"],
            "rows": dataset["rows"],
            "columns": dataset["columns"],
            "column_names": json.loads(dataset["column_names"]),
            "data_types": json.loads(dataset["data_types"]),
            "uploaded_at": dataset["uploaded_at"],
            "preview": df.head(5).fillna("").astype(str).to_dict(
                orient="records"
            )
        }

    finally:
        connection.close()


def delete_dataset(dataset_id):

    connection = get_connection()

    try:

        dataset = connection.execute("""
            SELECT stored_filename
            FROM datasets
            WHERE dataset_id = ?
        """, (dataset_id,)).fetchone()

        if dataset is None:
            return False

        file_path = DATASET_DIR / dataset["stored_filename"]

        connection.execute("""
            DELETE FROM datasets
            WHERE dataset_id = ?
        """, (dataset_id,))

        connection.commit()

        if file_path.is_file():
            file_path.unlink()

        return True

    finally:
        connection.close()
