from form_ocr_extractor.models import FieldModel, PageModel, FormModel
from form_ocr_extractor.dtos import GetFieldResponse, GetPageResponse, GetFormResponse


class GetFormMapper:
    @staticmethod
    def from_field_model_to_response(model: FieldModel) -> GetFieldResponse:
        return GetFieldResponse(name=model.name, coordinates=model.coordinates)

    @staticmethod
    def from_page_model_to_response(model: PageModel) -> GetPageResponse:
        return GetPageResponse(
            page_id=model.page_id,
            fields=[
                GetFormMapper.from_field_model_to_response(model=field) for field in model.fields
            ],
        )

    @staticmethod
    def from_form_model_to_response(model: FormModel) -> GetFormResponse:
        return GetFormResponse(
            form_uuid=model.form_uuid,
            pages=[GetFormMapper.from_page_model_to_response(model=page) for page in model.pages],
        )
