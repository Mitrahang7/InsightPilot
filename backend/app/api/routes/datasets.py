
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.profiling_service import generate_profile
from app.services.dataset_service import (
    process_dataset,
    get_all_datasets,
    get_dataset_by_id,
    delete_dataset
)

from app.schemas.dataset import DatasetUploadResponse


router = APIRouter(
    prefix="/api/datasets",
    tags=["Datasets"]
)


@router.post("/upload", response_model=DatasetUploadResponse)
def upload_dataset(file: UploadFile = File(...)):

    try:
        return process_dataset(file)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing the dataset."
        )

    finally:
        file.file.close()


@router.get("/")
def list_datasets():

    return {
        "datasets": get_all_datasets()
    }


@router.get("/{dataset_id}")
def dataset_details(dataset_id: str):

    try:
        dataset = get_dataset_by_id(dataset_id)

        if dataset is None:
            raise HTTPException(
                status_code=404,
                detail="Dataset not found."
            )

        return dataset

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve dataset details."
        )


@router.delete("/{dataset_id}")
def remove_dataset(dataset_id: str):

    try:

        deleted = delete_dataset(dataset_id)

        if not deleted:
            raise HTTPException(
                status_code=404,
                detail="Dataset not found."
            )

        return {
            "message": "Dataset deleted successfully.",
            "dataset_id": dataset_id
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to delete dataset."
        )

@router.get("/{dataset_id}/profile")
def dataset_profile(dataset_id: str):

    try:
        profile = generate_profile(dataset_id)

        if profile is None:
            raise HTTPException(
                status_code=404,
                detail="Dataset not found."
            )

        return profile

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to generate dataset profile."
        )