from pydantic import BaseModel, Field, field_validator


class UpdateFieldRequest(BaseModel):
    field_name: str = Field(description="New name for the field")
    coordinates: list[float] = Field(description="New bounding box [x0, y0, x1, y1]")

    @field_validator("coordinates")
    @classmethod
    def must_have_four_values(cls, v: list[float]) -> list[float]:
        if len(v) != 4:
            raise ValueError("coordinates must contain exactly 4 values: [x0, y0, x1, y1]")
        return v
