from __future__ import annotations

from contextlib import asynccontextmanager
from typing import Union, List, Dict, AsyncGenerator

from pydantic import BaseModel

from be.common.loggers.agents import _PerformanceLogger


class NullPerformanceLogger(_PerformanceLogger):
    """
    Null Object implementation of performance logger.
    Does nothing but provides the same methods as AgentPerformanceLogger.
    """

    @asynccontextmanager
    async def log_execution(
        self, agent_name: str
    ) -> AsyncGenerator[NullPerformanceLogger, None, None]:
        yield self

    def set_prompt(self, prompt: str) -> None:
        pass

    def set_token_info(self, token_usage: Dict) -> None:
        pass

    def set_agent_output(
        self, agent_output: Union[str, BaseModel, List[float]]
    ) -> None:
        pass
