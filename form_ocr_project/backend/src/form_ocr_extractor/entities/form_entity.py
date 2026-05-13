from pydantic import BaseModel, Field

from form_ocr_extractor.enums import FormIngestionStatusEnum


class FormEntity(BaseModel):
    file_name: str = Field(description="Original uploaded file name")
    ingestion_status: FormIngestionStatusEnum = Field(description="Ingestion status")
    page_ids: dict[int, str] = Field(description="Mapping of page number to page ID for this form")
