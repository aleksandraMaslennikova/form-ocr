from pydantic import BaseModel, Field


class GetFieldResponse(BaseModel):
    name: str = Field(description="Field name")
    coordinates: list[float] = Field(description="Bounding box [x0, y0, x1, y1]")


class GetPageResponse(BaseModel):
    page_number: int = Field(description="1-based page number")
    fields: list[GetFieldResponse] = Field(description="Fields on this page")


class GetFormResponse(BaseModel):
    form_uuid: str = Field(description="UUID of the form")
    pages: list[GetPageResponse] = Field(description="All pages with their fields")
