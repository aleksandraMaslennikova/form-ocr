from common.autowired import Autowired, service
from common.loggers import get_logger
from common.use_cases import _UseCase

from form_ocr_extractor.mappers import FormMapper
from form_ocr_extractor.models import FormModel
from form_ocr_extractor.repository import FormRepository

logger = get_logger(__name__)


@service
class GetFormUseCase(_UseCase[str, FormModel]):
    form_repository: FormRepository

    def __init__(self, form_repository: Autowired[FormRepository]):
        self.form_repository = form_repository

    async def execute(self, form_uuid: str) -> FormModel:
        logger.info(f"Loading pages for `{form_uuid}`...")
        pages_by_id = self.form_repository.get_all_pages(form_uuid)
        return FormModel(
            form_uuid=form_uuid,
            pages=[
                FormMapper.from_page_entity_to_model(entity=entity, page_id=page_id)
                for page_id, entity in pages_by_id.items()
            ],
        )
