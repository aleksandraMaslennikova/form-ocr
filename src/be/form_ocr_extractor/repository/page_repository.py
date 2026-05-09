from fastapi import status
from pathlib import Path

from common.autowired import Autowired, repository
from common.exceptions import CustomException
from common.loggers import get_logger

from configs import ResourcesConfig

from form_ocr_extractor.entities import PageEntity

logger = get_logger(__name__)


@repository
class PageRepository:
    form_dir: Path

    def __init__(self, resources_config: Autowired[ResourcesConfig]):
        self.form_dir = Path(resources_config.form_dir)

    def get(self, form_uuid: str, page_id: str) -> PageEntity:
        json_file = self._resolve_json_file(form_uuid, page_id)
        return PageEntity.model_validate_json(json_file.read_text())

    def save(self, form_uuid: str, page_id: str, entity: PageEntity) -> None:
        output_dir = self.form_dir / form_uuid / page_id
        output_dir.mkdir(parents=True, exist_ok=True)
        output_file = output_dir / f"{page_id}.json"
        output_file.write_text(entity.model_dump_json(indent=4))
        logger.info(f"Saved {len(entity.fields)} field(s) for page '{page_id}' → '{output_file}'")

    def _resolve_json_file(self, form_uuid: str, page_id: str) -> Path:
        form_path = self._resolve_form_path(form_uuid=form_uuid)

        page_path = form_path / page_id
        if not page_path.exists() or not page_path.is_dir():
            raise CustomException(
                message=f"Page '{page_id}' not found in form '{form_uuid}'",
                code=status.HTTP_404_NOT_FOUND,
            )

        json_file = page_path / f"{page_id}.json"
        if not json_file.exists():
            raise CustomException(
                message=f"Data file for page '{page_id}' not found in form '{form_uuid}'",
                code=status.HTTP_404_NOT_FOUND,
            )
        return json_file

    def _resolve_form_path(self, form_uuid: str) -> Path:
        form_path = self.form_dir / form_uuid
        if not form_path.exists() or not form_path.is_dir():
            raise CustomException(
                message=f"Form '{form_uuid}' not found", code=status.HTTP_404_NOT_FOUND
            )
        return form_path
