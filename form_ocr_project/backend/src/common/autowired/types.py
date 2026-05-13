from typing import Type, TypeVar, Annotated
from fastapi import Depends
from .core.dependencies import provider_for

T = TypeVar("T")

class AutowiredMeta(type):
    def __getitem__(cls, item: Type[T]) -> Type[T]:
        # Return the actual type for IDE recognition
        return Annotated[item, Depends(provider_for(item))]

class Autowired(metaclass=AutowiredMeta):
    """
    Dependency Injection marker.
    Usage:
        repo: Autowired[UserRepository]
    """
    pass