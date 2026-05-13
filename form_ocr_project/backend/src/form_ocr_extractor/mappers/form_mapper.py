from form_ocr_extractor.entities import FieldEntity, FormEntity, PageEntity
from form_ocr_extractor.enums import FormIngestionStatusEnum
from form_ocr_extractor.models import FieldModel, PageModel, FormModel
from form_ocr_extractor.dtos import (
    AddFieldRequest,
    GetFieldResponse,
    GetPageResponse,
    GetFormResponse,
    UpdateFieldRequest,
)


class FormMapper:
    @staticmethod
    def from_field_request_to_model(request: AddFieldRequest | UpdateFieldRequest) -> FieldModel:
        return FieldModel(name=request.field_name, coordinates=request.coordinates)

    @staticmethod
    def from_field_model_to_entity(model: FieldModel) -> FieldEntity:
        return FieldEntity(name=model.name, coordinates=model.coordinates)

    @staticmethod
    def from_page_model_to_entity(model: PageModel) -> PageEntity:
        return PageEntity(
            page_number=model.page_number,
            fields=[FormMapper.from_field_model_to_entity(model=fm) for fm in model.fields],
        )

    @staticmethod
    def from_form_model_to_entity(
        model: FormModel, file_name: str, ingestion_status: FormIngestionStatusEnum
    ) -> FormEntity:
        return FormEntity(
            file_name=file_name,
            ingestion_status=ingestion_status,
            page_ids={page.page_number: page.page_id for page in model.pages},
        )

    @staticmethod
    def from_field_entity_to_model(entity: FieldEntity) -> FieldModel:
        return FieldModel(name=entity.name, coordinates=entity.coordinates)

    @staticmethod
    def from_page_entity_to_model(entity: PageEntity, page_id: str) -> PageModel:
        return PageModel(
            page_id=page_id,
            page_number=entity.page_number,
            fields=[FormMapper.from_field_entity_to_model(entity=fe) for fe in entity.fields],
        )

    @staticmethod
    def from_field_model_to_response(model: FieldModel) -> GetFieldResponse:
        return GetFieldResponse(name=model.name, coordinates=model.coordinates)

    @staticmethod
    def from_page_model_to_response(model: PageModel) -> GetPageResponse:
        return GetPageResponse(
            page_number=model.page_number,
            fields=[FormMapper.from_field_model_to_response(model=field) for field in model.fields],
        )

    @staticmethod
    def from_form_model_to_response(model: FormModel) -> GetFormResponse:
        return GetFormResponse(
            form_uuid=model.form_uuid,
            pages=[FormMapper.from_page_model_to_response(model=page) for page in model.pages],
        )
