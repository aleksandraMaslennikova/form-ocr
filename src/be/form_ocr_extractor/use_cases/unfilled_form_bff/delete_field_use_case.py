from fastapi import status

from common.autowired import Autowired, service
from common.exceptions import CustomException
from common.loggers import get_logger
from common.use_cases import _UseCase

from form_ocr_extractor.models import DeleteFieldModel
from form_ocr_extractor.repository import PageRepository

logger = get_logger(__name__)


@service
class DeleteFieldUseCase(_UseCase[DeleteFieldModel, None]):
    page_repository: PageRepository

    def __init__(self, page_repository: Autowired[PageRepository]):
        self.page_repository = page_repository

    async def execute(self, model: DeleteFieldModel) -> None:
        logger.info(
            f"Deleting field '{model.updated_field.name}' on page '{model.page_id}' "
            f"of form '{model.form_uuid}'..."
        )
        entity = self.page_repository.get(model.form_uuid, model.page_id)

        if not any(fe.name == model.field_name for fe in entity.fields):
            raise CustomException(
                message=f"Field '{model.field_name}' not found on page '{model.page_id}'",
                code=status.HTTP_404_NOT_FOUND,
            )

        entity.fields = [fe for fe in entity.fields if fe.name != model.field_name]
        self.page_repository.save(model.form_uuid, model.page_id, entity)
        logger.info(
            f"Deleted field '{model.field_name}' from page '{model.page_id}' of form '{model.form_uuid}'"
        )
