from pydantic import BaseModel, Field


class DeleteFieldModel(BaseModel):
    form_uuid: str = Field(description="UUID of the form")
    page_id: str = Field(description="Page identifier")
    field_name: str = Field(description="Name of the field to delete")
