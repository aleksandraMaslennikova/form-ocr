from pydantic import BaseModel, Field, field_serializer, field_validator


class FieldEntity(BaseModel):
    name: str = Field(description="Field name")
    coordinates: list[float] = Field(description="Bounding box [x0, y0, x1, y1]")


class PageEntity(BaseModel):
    page_number: int = Field(description="1-based page number")
    fields: list[FieldEntity] = Field(description="Fields in the page")

    @field_serializer("fields")
    def serialize_fields(self, fields: list[FieldEntity]) -> dict[str, list[float]]:
        return {f.name: f.coordinates for f in fields}

    @field_validator("fields", mode="before")
    @classmethod
    def validate_fields(cls, v: list | dict) -> list:
        if isinstance(v, dict):
            return [FieldEntity(name=name, coordinates=coords) for name, coords in v.items()]
        return v
