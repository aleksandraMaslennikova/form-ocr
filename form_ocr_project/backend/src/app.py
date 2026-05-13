from fastapi import FastAPI

from common.exceptions import CustomException
from common.autowired import lifespan
from common.handlers import custom_exception_handler

from form_ocr_extractor.routers import routers


app = FastAPI(
    title="Base OCR Form Recognizer",
    description="BFF of the OCR Form Recognizer",
    root_path="/",
    lifespan=lifespan,
)

#   EXCEPTION HANDLERS
app.add_exception_handler(CustomException, custom_exception_handler)

#   ROUTERS
for router in routers:
    app.include_router(router)
