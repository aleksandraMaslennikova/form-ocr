import json
from fastapi import status
from pathlib import Path

from common.autowired import Autowired, service
from common.exceptions import CustomException
from common.loggers import get_logger
from common.use_cases import _UseCase

from configs import ResourcesConfig

from form_ocr_extractor.models import FormModel, FieldModel, PageModel

logger = get_logger(__name__)


@service
class GetFormUseCase(_UseCase[str, FormModel]):
    form_dir: Path

    def __init__(self, resources_config: Autowired[ResourcesConfig]):
        self.form_dir = Path(resources_config.form_dir)

    async def execute(self, form_uuid: str) -> FormModel:
        form_path = self.form_dir / form_uuid
        if not form_path.exists() or not form_path.is_dir():
            raise CustomException(
                message=f"Form '{form_uuid}' not found", code=status.HTTP_404_NOT_FOUND
            )

        return FormModel(form_uuid=form_uuid, pages=self.get_all_pages(form_path=form_path))

    def get_all_pages(self, form_path: Path) -> list[PageModel]:
        logger.info(f"Loading pages from '{form_path}'...")
        pages = list()
        for page_dir in sorted(form_path.iterdir()):
            if not page_dir.is_dir():
                continue

            page_id = page_dir.name
            json_file = page_dir / f"{page_id}.json"
            if not json_file.exists():
                logger.warning(f"No JSON file for page '{page_id}' in form, skipping.")
                continue

            pages.append(
                PageModel(
                    page_id=page_id,
                    fields=self.get_all_fields(json_file=json_file),
                )
            )
        return pages

    @staticmethod
    def get_all_fields(json_file: Path) -> list[FieldModel]:
        logger.info(f"Loading fields from '{json_file}'...")
        raw = json.loads(json_file.read_text())
        return [FieldModel(name=name, coordinates=coords) for name, coords in raw.items()]
