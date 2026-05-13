from uuid import uuid4

import fitz
from PIL import Image, ImageOps
from pylibdmtx.pylibdmtx import decode

from common.autowired import Autowired, service
from common.loggers import get_logger
from common.use_cases import _UseCase

from form_ocr_extractor.entities import FieldEntity, FormEntity, PageEntity
from form_ocr_extractor.enums import FormIngestionStatusEnum
from form_ocr_extractor.mappers import FormMapper
from form_ocr_extractor.models import UploadedFileModel, PageModel, FieldModel
from form_ocr_extractor.repository import FormRepository, PageRepository

logger = get_logger(__name__)


@service
class ExtractFieldCoordinatesUseCase(_UseCase[UploadedFileModel, str]):
    page_repository: PageRepository
    form_repository: FormRepository

    def __init__(
        self,
        page_repository: Autowired[PageRepository],
        form_repository: Autowired[FormRepository],
    ):
        self.page_repository = page_repository
        self.form_repository = form_repository

    async def execute(self, file: UploadedFileModel) -> str:
        form_uuid = str(uuid4())
        logger.info(f"Processing form '{file.name}', assigned UUID: {form_uuid}")

        page_ids = dict()
        with fitz.open(stream=file.content, filetype="pdf") as pdf:
            for page_num in range(len(pdf)):
                page = pdf.load_page(page_num)
                page_model = PageModel(page_id=str(page_num + 1), page_number=page_num + 1)
                page_model = self._resolve_page_id(model=page_model, page=page)
                page_model = self._extract_fields(model=page_model, page=page)
                self._save_page_fields(model=page_model, form_uuid=form_uuid)
                page_ids[page_model.page_number] = page_model.page_id

        self.form_repository.save_pdf(
            form_uuid=form_uuid, file_name=file.name, content=file.content
        )
        self.form_repository.save(
            form_uuid=form_uuid,
            entity=FormEntity(
                file_name=file.name,
                page_ids=page_ids,
                ingestion_status=FormIngestionStatusEnum.UPLOADED,
            ),
        )
        return form_uuid

    @staticmethod
    def _resolve_page_id(model: PageModel, page: fitz.Page) -> PageModel:
        logger.info(f"Finding data matrix page id for `{model.page_id}`...")
        rect = page.rect
        clip = fitz.Rect(rect.width * 0.6, rect.height * 0.8, rect.width, rect.height)
        pix = page.get_pixmap(matrix=fitz.Matrix(3, 3), clip=clip)
        gray = ImageOps.grayscale(Image.frombytes("RGB", [pix.width, pix.height], pix.samples))

        decoded = decode(gray)
        if decoded:
            model.page_id = decoded[0].data.decode("utf-8")
            logger.info(f"Page {model.page_id}: Data Matrix found → page_id='{model.page_id}'")

        return model

    @staticmethod
    def _extract_fields(model: PageModel, page: fitz.Page) -> PageModel:
        logger.info(f"Extracting editable field coordinates from page `{model.page_id}`...")
        model.fields = [
            FieldModel(
                name=widget.field_name,
                coordinates=[
                    round(widget.rect.x0, 2),
                    round(widget.rect.y0, 2),
                    round(widget.rect.x1, 2),
                    round(widget.rect.y1, 2),
                ],
            )
            for widget in page.widgets()
            if widget.field_name
        ]
        return model

    def _save_page_fields(self, model: PageModel, form_uuid: str) -> None:
        logger.info(
            f"Persisting extracted fields for page `{model.page_id}` under form UUID `{form_uuid}`..."
        )
        self.page_repository.save(
            form_uuid=form_uuid,
            page_id=model.page_id,
            entity=FormMapper.from_page_model_to_entity(model=model),
        )
