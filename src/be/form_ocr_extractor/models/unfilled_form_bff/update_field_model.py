from pydantic import BaseModel, Field

from form_ocr_extractor.models import FieldModel


class UpdateFieldModel(BaseModel):
    form_uuid: str = Field(description="UUID of the form")
    page_number: int = Field(description="1-based page number")
    current_field_name: str = Field(description="Existing field name (from path)")

    updated_field: FieldModel = Field(description="Updated field information")
