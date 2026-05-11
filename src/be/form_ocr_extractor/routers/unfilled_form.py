from fastapi import APIRouter, status, UploadFile

from common.autowired import Autowired
from common.exceptions import CustomException

from form_ocr_extractor.dtos import ExtractFieldCoordinatesResponse
from form_ocr_extractor.models import UploadedFileModel
from form_ocr_extractor.use_cases import ExtractFieldCoordinatesUseCase

unfilled_form_router = APIRouter(prefix="/unfilled-form", tags=["Unfilled Form"])


@unfilled_form_router.post(
    "/extract-field-coordinates",
    summary="Extract field coordinates from an unfilled PDF form",
    description=(
        "Accepts a PDF file, scans each page for a Data Matrix code to use as page identifier "
        "(falls back to page number if absent), extracts editable field coordinates, "
        "and persists them as JSON files under resources/form/{uuid}/{page_id}/{page_id}.json."
    ),
    status_code=status.HTTP_201_CREATED,
    response_model=ExtractFieldCoordinatesResponse,
)
async def extract_field_coordinates(
    file: UploadFile, use_case: Autowired[ExtractFieldCoordinatesUseCase]
) -> ExtractFieldCoordinatesResponse:
    if file.content_type != "application/pdf":
        raise CustomException(
            message="Only PDF files are accepted",
            code=status.HTTP_400_BAD_REQUEST,
        )
    file_model = UploadedFileModel(
        name=file.filename,
        mimetype=file.content_type,
        content=await file.read(),
    )
    form_uuid = await use_case(file_model)
    return ExtractFieldCoordinatesResponse(form_uuid=form_uuid)
