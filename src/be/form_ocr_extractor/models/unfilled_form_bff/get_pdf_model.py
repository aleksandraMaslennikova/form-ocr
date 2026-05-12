from pydantic import BaseModel


class GetPdfModel(BaseModel):
    content: bytes
    file_name: str
    mime_type: str
