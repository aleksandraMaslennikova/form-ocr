from common.autowired import Autowired, service
from common.loggers import get_logger
from common.use_cases import _UseCase

from form_ocr_extractor.mappers import FormMapper
from form_ocr_extractor.models import GetPageModel, PageModel
from form_ocr_extractor.repository import FormRepository, PageRepository

logger = get_logger(__name__)


@service
class GetPageUseCase(_UseCase[GetPageModel, PageModel]):
    form_repository: FormRepository
    page_repository: PageRepository

    def __init__(
        self,
        form_repository: Autowired[FormRepository],
        page_repository: Autowired[PageRepository],
    ):
        self.form_repository = form_repository
        self.page_repository = page_repository

    async def execute(self, model: GetPageModel) -> PageModel:
        logger.info(f"Getting page {model.page_number} from form '{model.form_uuid}'...")
        page_id = self.form_repository.resolve_page_id(
            form_uuid=model.form_uuid, page_number=model.page_number
        )
        entity = self.page_repository.get(form_uuid=model.form_uuid, page_id=page_id)
        return FormMapper.from_page_entity_to_model(entity=entity, page_id=page_id)
