from fastapi import status

from common.autowired import Autowired, service
from common.exceptions import CustomException
from common.loggers import get_logger
from common.use_cases import _UseCase

from form_ocr_extractor.mappers import FormMapper
from form_ocr_extractor.models import UpdateFieldModel, FieldModel
from form_ocr_extractor.repository import PageRepository

logger = get_logger(__name__)


@service
class UpdateFieldUseCase(_UseCase[UpdateFieldModel, FieldModel]):
    page_repository: PageRepository

    def __init__(self, page_repository: Autowired[PageRepository]):
        self.page_repository = page_repository

    async def execute(self, model: UpdateFieldModel) -> FieldModel:
        logger.info(
            f"Updating field '{model.updated_field.name}' on page '{model.page_id}' "
            f"of form '{model.form_uuid}'..."
        )
        entity = self.page_repository.get(form_uuid=model.form_uuid, page_id=model.page_id)

        if not any(fe.name == model.current_field_name for fe in entity.fields):
            raise CustomException(
                message=f"Field '{model.current_field_name}' not found on page '{model.page_id}'",
                code=status.HTTP_404_NOT_FOUND,
            )

        entity.fields = [
            (
                FormMapper.from_field_model_to_entity(model=model.updated_field)
                if fe.name == model.current_field_name
                else fe
            )
            for fe in entity.fields
        ]
        self.page_repository.save(form_uuid=model.form_uuid, page_id=model.page_id, entity=entity)
        logger.info(
            f"Updated field '{model.current_field_name}' → '{model.updated_field.name}' "
            f"on page '{model.page_id}' of form '{model.form_uuid}'"
        )
        return model.updated_field
