from common.autowired import Autowired, service
from common.loggers import get_logger
from common.use_cases import _UseCase

from form_ocr_extractor.mappers import FormMapper
from form_ocr_extractor.models import FormModel
from form_ocr_extractor.repository import FormRepository, PageRepository

logger = get_logger(__name__)


@service
class GetFormUseCase(_UseCase[str, FormModel]):
    form_repository: FormRepository
    page_repository: PageRepository

    def __init__(
        self,
        form_repository: Autowired[FormRepository],
        page_repository: Autowired[PageRepository],
    ):
        self.form_repository = form_repository
        self.page_repository = page_repository

    async def execute(self, form_uuid: str) -> FormModel:
        logger.info(f"Loading pages for form '{form_uuid}'...")
        form_entity = self.form_repository.get_form(form_uuid=form_uuid)
        pages = [
            FormMapper.from_page_entity_to_model(
                entity=self.page_repository.get(form_uuid=form_uuid, page_id=page_id),
                page_id=page_id,
            )
            for page_id in form_entity.page_ids.values()
        ]
        return FormModel(form_uuid=form_uuid, pages=pages)
