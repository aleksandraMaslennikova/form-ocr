from pydantic import BaseModel, Field


class DeleteFieldModel(BaseModel):
    form_uuid: str = Field(description="UUID of the form")
    page_number: int = Field(description="1-based page number")
    field_name: str = Field(description="Name of the field to delete")
