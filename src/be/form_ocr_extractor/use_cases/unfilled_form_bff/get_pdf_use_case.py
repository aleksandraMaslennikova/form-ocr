from common.autowired import Autowired, service
from common.loggers import get_logger
from common.use_cases import _UseCase

from form_ocr_extractor.models import GetPdfModel
from form_ocr_extractor.repository import FormRepository

logger = get_logger(__name__)


@service
class GetPdfUseCase(_UseCase[str, GetPdfModel]):
    form_repository: FormRepository

    def __init__(self, form_repository: Autowired[FormRepository]):
        self.form_repository = form_repository

    async def execute(self, form_uuid: str) -> GetPdfModel:
        logger.info(f"Retrieving PDF for form '{form_uuid}'...")
        content, file_name = self.form_repository.get_pdf(form_uuid=form_uuid)
        return GetPdfModel(content=content, file_name=file_name, mime_type="application/pdf")
