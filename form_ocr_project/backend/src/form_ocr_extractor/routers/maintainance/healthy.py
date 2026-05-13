from fastapi import APIRouter, Response, status

from common.dtos import HealthyResponse
from common.enums import HealthyStatusEnum
from common.loggers import get_logger

logger = get_logger(__name__)

health_router = APIRouter(tags=["Maintenance Utilities"])


@health_router.get(
    "/healthy",
    summary="Check if the service is running",
    description="Returns `OK` if the microservice is running. Otherwise, returns `KO`",
    response_model_exclude_none=True,
    responses={
        status.HTTP_200_OK: {
            "model": HealthyResponse,
            "description": "Health check successful",
            "content": {"application/json": {"example": {"status": HealthyStatusEnum.OK}}},
        },
        status.HTTP_503_SERVICE_UNAVAILABLE: {
            "model": HealthyResponse,
            "description": "Health check failed",
            "content": {"application/json": {"example": {"status": HealthyStatusEnum.KO}}},
        },
    },
)
async def healthy(response: Response) -> HealthyResponse:
    try:
        response.status_code = status.HTTP_200_OK
        return HealthyResponse(status=HealthyStatusEnum.OK)
    except Exception as e:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return HealthyResponse(status=HealthyStatusEnum.KO)
