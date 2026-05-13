from pydantic import BaseModel, Field, ConfigDict


class UploadedFileModel(BaseModel):
    model_config = ConfigDict(frozen=True)

    name: str = Field(description="File name")
    mimetype: str = Field(description="File MIME type")
    content: bytes = Field(description="File content")
