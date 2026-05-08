from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

from common.autowired import configuration


@configuration
class ResourcesConfig(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="RESOURCES_",
        env_file_encoding="utf-8",
        case_sensitive=False,
        frozen=True,
        extra="ignore",
    )

    form_dir: str = Field(description="Path to form storage in resources directory")
