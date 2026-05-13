from fastapi import status

from common.autowired import Autowired, service
from common.exceptions import CustomException
from common.loggers import get_logger
from common.use_cases import _UseCase

from form_ocr_extractor.mappers import FormMapper
from form_ocr_extractor.models import UpdateFieldModel, FieldModel
from form_ocr_extractor.repository import FormRepository, PageRepository

logger = get_logger(__name__)


@service
class UpdateFieldUseCase(_UseCase[UpdateFieldModel, FieldModel]):
    form_repository: FormRepository
    page_repository: PageRepository

    def __init__(
        self,
        form_repository: Autowired[FormRepository],
        page_repository: Autowired[PageRepository],
    ):
        self.form_repository = form_repository
        self.page_repository = page_repository

    async def execute(self, model: UpdateFieldModel) -> FieldModel:
        logger.info(
            f"Updating field '{model.updated_field.name}' on page {model.page_number} "
            f"of form '{model.form_uuid}'..."
        )
        page_id = self.form_repository.resolve_page_id(
            form_uuid=model.form_uuid, page_number=model.page_number
        )
        entity = self.page_repository.get(form_uuid=model.form_uuid, page_id=page_id)

        if not any(fe.name == model.current_field_name for fe in entity.fields):
            raise CustomException(
                message=f"Field '{model.current_field_name}' not found on page {model.page_number}",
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
        self.page_repository.save(form_uuid=model.form_uuid, page_id=page_id, entity=entity)
        logger.info(
            f"Updated field '{model.current_field_name}' → '{model.updated_field.name}' "
            f"on page {model.page_number} of form '{model.form_uuid}'"
        )
        return model.updated_field
