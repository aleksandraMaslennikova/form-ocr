from fastapi import APIRouter, status, Response

from common.autowired import Autowired
from form_ocr_extractor.dtos import GetFormResponse

from form_ocr_extractor.mappers import (
    GetFormMapper,
)
from form_ocr_extractor.use_cases import (
    GetFormUseCase,
)

unfilled_form_bff_router = APIRouter(prefix="/unfilled-form", tags=["Unfilled Form BFF"])


@unfilled_form_bff_router.get(
    "/{form_uuid}",
    summary="Get all pages and fields for a form",
    description="Returns all pages with their field names and coordinates for the given form UUID.",
    status_code=status.HTTP_200_OK,
    response_model=GetFormResponse,
)
async def get_form(form_uuid: str, use_case: Autowired[GetFormUseCase]) -> GetFormResponse:
    form_model = await use_case(form_uuid)
    return GetFormMapper.from_form_model_to_response(model=form_model)
