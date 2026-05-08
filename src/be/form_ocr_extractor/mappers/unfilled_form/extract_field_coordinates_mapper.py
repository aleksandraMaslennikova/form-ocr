from fastapi import UploadFile

from form_ocr_extractor.models import UploadedFileModel


class ExtractFieldCoordinatesMapper:
    @staticmethod
    async def from_upload_file_to_model(file: UploadFile) -> UploadedFileModel:
        return UploadedFileModel(
            name=file.filename,
            mimetype=file.content_type,
            content=await file.read(),
        )
