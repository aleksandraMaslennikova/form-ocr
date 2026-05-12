from pydantic import BaseModel, Field


class FormEntity(BaseModel):
    file_name: str = Field(description="Original uploaded file name")
    page_ids: dict[int, str] = Field(description="Mapping of page number to page ID for this form")
