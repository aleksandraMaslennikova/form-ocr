from pydantic import BaseModel, Field

from form_ocr_extractor.models import FieldModel


class AddFieldModel(BaseModel):
    form_uuid: str = Field(description="UUID of the form")
    page_number: int = Field(description="1-based page number")

    field: FieldModel = Field(description="Field to add")
