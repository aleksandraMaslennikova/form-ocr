from __future__ import annotations

from abc import ABC, abstractmethod
from contextlib import asynccontextmanager
from typing import AsyncGenerator, Dict, List, Union

from pydantic import BaseModel

from be.common.loggers import get_logger
from be.common import AgentPerformanceLogModel


class _PerformanceLogger(ABC):
    logger = get_logger(__name__)
    log: AgentPerformanceLogModel

    @abstractmethod
    @asynccontextmanager
    async def log_execution(
        self, agent_name: str
    ) -> AsyncGenerator[_PerformanceLogger, None, None]:
        raise NotImplementedError

    @abstractmethod
    def set_prompt(self, prompt: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def set_token_info(self, token_usage: Dict) -> None:
        raise NotImplementedError

    @abstractmethod
    def set_agent_output(
        self, agent_output: Union[str, BaseModel, List[float]]
    ) -> None:
        raise NotImplementedError
