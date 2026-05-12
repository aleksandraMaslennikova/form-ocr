from pydantic import BaseModel, Field, field_serializer


class FieldModel(BaseModel):
    name: str = Field(description="Field name")
    coordinates: list[float] = Field(description="Bounding box [x0, y0, x1, y1]")


class PageModel(BaseModel):
    page_id: str = Field(
        description="Page identifier derived from the Data Matrix code, or page number fallback when no code is present"
    )
    page_number: int = Field(description="1-based page number")
    fields: list[FieldModel] = Field(default_factory=list, description="Fields on this page")

    @field_serializer("fields")
    def serialize_fields(self, fields: list[FieldModel]) -> dict:
        return {field.name: field.coordinates for field in fields}


class FormModel(BaseModel):
    form_uuid: str = Field(description="UUID of the form")
    pages: list[PageModel] = Field(description="All pages with their fields")
