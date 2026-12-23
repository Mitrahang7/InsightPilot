from pydantic import BaseModel
from typing import List, Any


class DatasetUploadResponse(BaseModel):
    message: str
    dataset_id: str
    filename: str
    file_format: str
    rows: int
    columns: int
    column_names: List[str]
    data_types: dict[str, str]
    preview: List[dict[str, Any]]