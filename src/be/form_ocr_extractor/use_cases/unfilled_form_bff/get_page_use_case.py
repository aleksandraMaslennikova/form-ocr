from common.autowired import Autowired, service
from common.loggers import get_logger
from common.use_cases import _UseCase

from form_ocr_extractor.mappers import FormMapper
from form_ocr_extractor.models import GetPageModel, PageModel
from form_ocr_extractor.repository import PageRepository

logger = get_logger(__name__)


@service
class GetPageUseCase(_UseCase[GetPageModel, PageModel]):
    page_repository: PageRepository

    def __init__(self, page_repository: Autowired[PageRepository]):
        self.page_repository = page_repository

    async def execute(self, model: GetPageModel) -> PageModel:
        logger.info(f"Getting the page `{model.page_id} from form `{model.form_uuid}`...")
        entity = self.page_repository.get(model.form_uuid, model.page_id)
        return FormMapper.from_page_entity_to_model(entity=entity, page_id=model.page_id)
