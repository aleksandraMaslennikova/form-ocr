from fastapi import APIRouter, status, Response

from common.autowired import Autowired

from form_ocr_extractor.dtos import (
    GetFormResponse,
    GetPageResponse,
    GetFieldResponse,
    AddFieldRequest,
    UpdateFieldRequest,
)
from form_ocr_extractor.mappers import FormMapper
from form_ocr_extractor.models import (
    GetPageModel,
    AddFieldModel,
    UpdateFieldModel,
    DeleteFieldModel,
)
from form_ocr_extractor.use_cases import (
    GetFormUseCase,
    GetPageUseCase,
    AddFieldUseCase,
    UpdateFieldUseCase,
    DeleteFieldUseCase,
    GetPdfUseCase,
)

unfilled_form_bff_router = APIRouter(prefix="/unfilled-form", tags=["Unfilled Form BFF"])


@unfilled_form_bff_router.get(
    "/{form_uuid}/pdf",
    summary="Download the PDF file for a form",
    description="Returns the original PDF file associated with the given form UUID.",
    status_code=status.HTTP_200_OK,
)
async def get_pdf(form_uuid: str, use_case: Autowired[GetPdfUseCase]) -> Response:
    model = await use_case(form_uuid)
    return Response(
        content=model.content,
        media_type=model.mime_type,
        headers={"Content-Disposition": f'attachment; filename="{model.file_name}"'},
    )


@unfilled_form_bff_router.get(
    "/{form_uuid}",
    summary="Get all pages and fields for a form",
    description="Returns all pages with their field names and coordinates for the given form UUID.",
    status_code=status.HTTP_200_OK,
    response_model=GetFormResponse,
)
async def get_form(form_uuid: str, use_case: Autowired[GetFormUseCase]) -> GetFormResponse:
    form_model = await use_case(form_uuid)
    return FormMapper.from_form_model_to_response(model=form_model)


@unfilled_form_bff_router.get(
    "/{form_uuid}/pages/{page_number}",
    summary="Get fields for a single page",
    description="Returns the field names and coordinates for the specified page of a form.",
    status_code=status.HTTP_200_OK,
    response_model=GetPageResponse,
)
async def get_page(
    form_uuid: str,
    page_number: int,
    use_case: Autowired[GetPageUseCase],
) -> GetPageResponse:
    model = GetPageModel(form_uuid=form_uuid, page_number=page_number)
    page_model = await use_case(model)
    return FormMapper.from_page_model_to_response(model=page_model)


@unfilled_form_bff_router.post(
    "/{form_uuid}/pages/{page_number}/fields",
    summary="Add a new field to a page",
    description="Adds a new named field with its bounding box coordinates to the specified page.",
    status_code=status.HTTP_201_CREATED,
    response_model=GetFieldResponse,
)
async def add_field(
    form_uuid: str,
    page_number: int,
    request: AddFieldRequest,
    use_case: Autowired[AddFieldUseCase],
) -> GetFieldResponse:
    model = AddFieldModel(
        form_uuid=form_uuid,
        page_number=page_number,
        field=FormMapper.from_field_request_to_model(request=request),
    )
    field_model = await use_case(model)
    return FormMapper.from_field_model_to_response(model=field_model)


@unfilled_form_bff_router.put(
    "/{form_uuid}/pages/{page_number}/fields/{field_name}",
    summary="Update a field's name and/or coordinates",
    description="Replaces the field identified by its current name with the new name and coordinates.",
    status_code=status.HTTP_200_OK,
    response_model=GetFieldResponse,
)
async def update_field(
    form_uuid: str,
    page_number: int,
    field_name: str,
    request: UpdateFieldRequest,
    use_case: Autowired[UpdateFieldUseCase],
) -> GetFieldResponse:
    model = UpdateFieldModel(
        form_uuid=form_uuid,
        page_number=page_number,
        current_field_name=field_name,
        updated_field=FormMapper.from_field_request_to_model(request=request),
    )
    field_model = await use_case(model)
    return FormMapper.from_field_model_to_response(model=field_model)


@unfilled_form_bff_router.delete(
    "/{form_uuid}/pages/{page_number}/fields/{field_name}",
    summary="Delete a field from a page",
    description="Removes the named field from the page. Returns 204 No Content on success.",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_field(
    form_uuid: str,
    page_number: int,
    field_name: str,
    use_case: Autowired[DeleteFieldUseCase],
) -> Response:
    model = DeleteFieldModel(
        form_uuid=form_uuid,
        page_number=page_number,
        field_name=field_name,
    )
    await use_case(model)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
