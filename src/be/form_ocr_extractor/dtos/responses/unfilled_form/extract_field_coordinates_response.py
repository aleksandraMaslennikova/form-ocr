from pydantic import BaseModel, Field


class ExtractFieldCoordinatesResponse(BaseModel):
    form_uuid: str = Field(
        description="UUID of the document that was associated to the document on upload"
    )
