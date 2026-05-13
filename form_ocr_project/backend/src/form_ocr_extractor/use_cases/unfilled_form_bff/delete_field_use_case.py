from fastapi import status

from common.autowired import Autowired, service
from common.exceptions import CustomException
from common.loggers import get_logger
from common.use_cases import _UseCase

from form_ocr_extractor.models import DeleteFieldModel
from form_ocr_extractor.repository import FormRepository, PageRepository

logger = get_logger(__name__)


@service
class DeleteFieldUseCase(_UseCase[DeleteFieldModel, None]):
    form_repository: FormRepository
    page_repository: PageRepository

    def __init__(
        self,
        form_repository: Autowired[FormRepository],
        page_repository: Autowired[PageRepository],
    ):
        self.form_repository = form_repository
        self.page_repository = page_repository

    async def execute(self, model: DeleteFieldModel) -> None:
        logger.info(
            f"Deleting field '{model.field_name}' from page {model.page_number} "
            f"of form '{model.form_uuid}'..."
        )
        page_id = self.form_repository.resolve_page_id(
            form_uuid=model.form_uuid, page_number=model.page_number
        )
        entity = self.page_repository.get(form_uuid=model.form_uuid, page_id=page_id)

        if not any(fe.name == model.field_name for fe in entity.fields):
            raise CustomException(
                message=f"Field '{model.field_name}' not found on page {model.page_number}",
                code=status.HTTP_404_NOT_FOUND,
            )

        entity.fields = [fe for fe in entity.fields if fe.name != model.field_name]
        self.page_repository.save(form_uuid=model.form_uuid, page_id=page_id, entity=entity)
        logger.info(
            f"Deleted field '{model.field_name}' from page {model.page_number} of form '{model.form_uuid}'"
        )
