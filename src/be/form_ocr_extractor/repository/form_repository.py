from pathlib import Path

from fastapi import status

from common.autowired import Autowired, repository
from common.exceptions import CustomException
from common.loggers import get_logger

from configs import ResourcesConfig
from form_ocr_extractor.entities import FormEntity

logger = get_logger(__name__)


@repository
class FormRepository:
    form_dir: Path

    def __init__(self, resources_config: Autowired[ResourcesConfig]):
        self.form_dir = Path(resources_config.form_dir)

    def get_form(self, form_uuid: str) -> FormEntity:
        logger.info(f"Reading form metadata for '{form_uuid}'...")
        form_file = self.form_dir / form_uuid / "form.json"
        if not form_file.exists():
            raise CustomException(
                message=f"Form '{form_uuid}' not found",
                code=status.HTTP_404_NOT_FOUND,
            )
        return FormEntity.model_validate_json(form_file.read_text())

    def resolve_page_id(self, form_uuid: str, page_number: int) -> str:
        logger.info(f"Resolving page number {page_number} for form '{form_uuid}'...")
        form_entity = self.get_form(form_uuid=form_uuid)
        if page_number not in form_entity.page_ids:
            raise CustomException(
                message=f"Page {page_number} not found in form '{form_uuid}'",
                code=status.HTTP_404_NOT_FOUND,
            )
        return form_entity.page_ids[page_number]

    def save(self, form_uuid: str, entity: FormEntity) -> None:
        logger.info(f"Saving form metadata for '{form_uuid}'...")
        form_path = self.form_dir / form_uuid
        form_path.mkdir(parents=True, exist_ok=True)
        output_file = form_path / "form.json"
        output_file.write_text(entity.model_dump_json(indent=4))
        logger.info(f"Saved form metadata for '{form_uuid}' → '{output_file}'")

    def get_pdf(self, form_uuid: str) -> tuple[bytes, str]:
        logger.info(f"Retrieving PDF for form '{form_uuid}'...")
        form_entity = self.get_form(form_uuid=form_uuid)
        pdf_file = self.form_dir / form_uuid / form_entity.file_name
        if not pdf_file.exists():
            raise CustomException(
                message=f"PDF file for form '{form_uuid}' not found",
                code=status.HTTP_404_NOT_FOUND,
            )
        return pdf_file.read_bytes(), form_entity.file_name

    def save_pdf(self, form_uuid: str, file_name: str, content: bytes) -> None:
        logger.info(f"Saving PDF '{file_name}' for form '{form_uuid}'...")
        form_path = self.form_dir / form_uuid
        form_path.mkdir(parents=True, exist_ok=True)
        pdf_file = form_path / file_name
        pdf_file.write_bytes(content)
        logger.info(f"Saved PDF '{file_name}' for form '{form_uuid}' → '{pdf_file}'")
