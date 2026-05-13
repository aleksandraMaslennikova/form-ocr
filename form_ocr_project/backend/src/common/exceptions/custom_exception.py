from common.loggers import get_logger

logger = get_logger(__name__)


class CustomException(Exception):
    message: str
    code: int

    def __init__(self, message: str, code: int):
        self.message = message
        self.code = code

        super().__init__(message)

        logger.error(str(self))

    def __str__(self) -> str:
        return f"{self.__class__.__name__} (status code {self.code}): {self.message}"
