from typing import Optional, Dict

from pydantic import BaseModel, Field

from common.enums import HealthyStatusEnum


class HealthyResponse(BaseModel):
    status: HealthyStatusEnum = Field(
        default=HealthyStatusEnum.KO, description="The status of the internal service"
    )

    db_connections: Optional[Dict[str, HealthyStatusEnum]] = Field(
        default=None, description="The status of each db connection"
    )
    configs: Optional[Dict[str, HealthyStatusEnum]] = Field(
        default=None,
        description="The status of each config file (composed from environment variables)",
    )
    cache: Optional[Dict[str, HealthyStatusEnum]] = Field(
        default=None,
        description="The status of each cached model (whether the model was successfully loaded)",
    )
    clients: Optional[Dict[str, HealthyStatusEnum]] = Field(
        default=None,
        description="The status of each clients (whether they respond to /healthy call)",
    )
