from pydantic import BaseModel, Field, field_validator


class AddFieldRequest(BaseModel):
    field_name: str = Field(description="Name of the new field")
    coordinates: list[float] = Field(description="Bounding box [x0, y0, x1, y1]")

    @field_validator("coordinates")
    @classmethod
    def must_have_four_values(cls, v: list[float]) -> list[float]:
        if len(v) != 4:
            raise ValueError("coordinates must contain exactly 4 values: [x0, y0, x1, y1]")
        return v
