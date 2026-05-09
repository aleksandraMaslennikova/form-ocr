from pydantic import BaseModel, Field


class FormEntity(BaseModel):
    file_name: str = Field(description="Original uploaded file name")
    page_ids: list[str] = Field(description="Ordered list of page IDs belonging to this form")
