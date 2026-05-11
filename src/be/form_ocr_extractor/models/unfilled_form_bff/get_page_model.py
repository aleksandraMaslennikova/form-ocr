from pydantic import BaseModel, Field


class GetPageModel(BaseModel):
    form_uuid: str = Field(description="UUID of the form")
    page_id: str = Field(description="Page identifier")
