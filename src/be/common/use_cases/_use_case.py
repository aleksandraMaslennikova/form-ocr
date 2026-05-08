from abc import ABC, abstractmethod

from pydantic import BaseModel

from be.common.loggers import get_logger

logger = get_logger(__name__)

type Primitive = int | str | float | bool
type AllowedItem = BaseModel | Primitive
type AnyInput = AllowedItem | list[AllowedItem] | None
type AnyOutput = AllowedItem | list[AllowedItem] | None


class _UseCase[InputType: AnyInput, OutputType: AnyOutput](ABC):
    async def __call__(self, input_data: InputType, /) -> OutputType:
        logger.info(f"Use case `{self.__class__.__name__}` - starting execution...")
        try:
            result = await self.execute(input_data)
            logger.info(
                f"Use case `{self.__class__.__name__}` - successfully completed."
            )
            return result
        except Exception as e:
            logger.exception(
                f"Use case `{self.__class__.__name__}` - `{type(e).__name__}` error during the execution: {str(e)}"
            )
            raise

    @abstractmethod
    async def execute(self, input_data: InputType, /) -> OutputType:
        raise NotImplementedError
