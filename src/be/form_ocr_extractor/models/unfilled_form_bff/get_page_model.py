from pydantic import BaseModel, Field


class GetPageModel(BaseModel):
    form_uuid: str = Field(description="UUID of the form")
    page_number: int = Field(description="1-based page number")
