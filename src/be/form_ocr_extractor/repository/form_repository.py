from pathlib import Path

from common.autowired import Autowired, repository
from common.loggers import get_logger

from configs import ResourcesConfig
from form_ocr_extractor.entities import FormEntity, PageEntity

logger = get_logger(__name__)


@repository
class FormRepository:
    form_dir: Path

    def __init__(self, resources_config: Autowired[ResourcesConfig]):
        self.form_dir = Path(resources_config.form_dir)

    def get_all_pages(self, form_uuid: str) -> dict[str, PageEntity]:
        form_path = self.form_dir / form_uuid
        pages = dict()
        for page_dir in sorted(form_path.iterdir()):
            if not page_dir.is_dir():
                continue
            page_id = page_dir.name
            json_file = page_dir / f"{page_id}.json"
            if not json_file.exists():
                logger.warning(
                    f"No JSON file for page '{page_id}' in form '{form_uuid}', skipping."
                )
                continue
            pages[page_id] = PageEntity.model_validate_json(json_file.read_text())
        return pages

    def save(self, form_uuid: str, entity: FormEntity) -> None:
        form_path = self.form_dir / form_uuid
        form_path.mkdir(parents=True, exist_ok=True)
        output_file = form_path / "form.json"
        output_file.write_text(entity.model_dump_json(indent=4))
        logger.info(f"Saved form metadata for '{form_uuid}' → '{output_file}'")

    def save_pdf(self, form_uuid: str, file_name: str, content: bytes) -> None:
        form_path = self.form_dir / form_uuid
        form_path.mkdir(parents=True, exist_ok=True)
        pdf_file = form_path / file_name
        pdf_file.write_bytes(content)
        logger.info(f"Saved PDF '{file_name}' for form '{form_uuid}' → '{pdf_file}'")
