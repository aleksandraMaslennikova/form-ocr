from fastapi import status

from common.autowired import Autowired, service
from common.exceptions import CustomException
from common.loggers import get_logger
from common.use_cases import _UseCase

from form_ocr_extractor.mappers import FormMapper
from form_ocr_extractor.models import AddFieldModel, FieldModel
from form_ocr_extractor.repository import FormRepository, PageRepository

logger = get_logger(__name__)


@service
class AddFieldUseCase(_UseCase[AddFieldModel, FieldModel]):
    form_repository: FormRepository
    page_repository: PageRepository

    def __init__(
        self,
        form_repository: Autowired[FormRepository],
        page_repository: Autowired[PageRepository],
    ):
        self.form_repository = form_repository
        self.page_repository = page_repository

    async def execute(self, model: AddFieldModel) -> FieldModel:
        logger.info(
            f"Adding field '{model.field.name}' to page {model.page_number} of form '{model.form_uuid}'..."
        )
        page_id = self.form_repository.resolve_page_id(
            form_uuid=model.form_uuid, page_number=model.page_number
        )
        page_entity = self.page_repository.get(form_uuid=model.form_uuid, page_id=page_id)

        if any(field_entity.name == model.field.name for field_entity in page_entity.fields):
            raise CustomException(
                message=f"Field '{model.field.name}' already exists on page {model.page_number}",
                code=status.HTTP_409_CONFLICT,
            )

        page_entity.fields.append(FormMapper.from_field_model_to_entity(model=model.field))
        self.page_repository.save(form_uuid=model.form_uuid, page_id=page_id, entity=page_entity)
        logger.info(
            f"Added field '{model.field.name}' to page {model.page_number} of form '{model.form_uuid}'"
        )
        return model.field
