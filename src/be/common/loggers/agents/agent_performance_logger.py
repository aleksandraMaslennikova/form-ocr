from __future__ import annotations

from contextlib import asynccontextmanager
from datetime import datetime
from typing import AsyncGenerator, Dict, List, Union

from pydantic import BaseModel

from be.common.autowired import AppContext
from be.common.loggers import get_logger
from be.common.loggers.agents import _PerformanceLogger
from be.common import AgentPerformanceLogMapper
from be.common import TRACE_ID
from be.common import AgentPerformanceLogModel
from be.common import AgentPerformanceLogRepository


class AgentPerformanceLogger(_PerformanceLogger):
    logger = get_logger(__name__)
    log: AgentPerformanceLogModel

    @asynccontextmanager
    async def log_execution(
        self, agent_name: str
    ) -> AsyncGenerator[AgentPerformanceLogger, None, None]:
        try:
            self.log = AgentPerformanceLogModel(
                agent_name=agent_name, trace_id=TRACE_ID.get()
            )
            self.log.time_start = datetime.now()

            yield self
        except Exception as e:
            self.log.exception = f"{type(e).__name__}: {str(e)}"
            raise
        finally:
            self.log.time_finish = datetime.now()

            self.logger.info(
                f"Saving `{self.log.agent_name}` agent performance log in the database..."
            )
            log_entity = AgentPerformanceLogMapper.from_model_to_entity(self.log)

            repository = AppContext.get(AgentPerformanceLogRepository)
            await repository.create_log(perf_log=log_entity)
            self.logger.info("Performance log successfully saved.")

    def set_prompt(self, prompt: str) -> None:
        self.log.prompt = prompt

    def set_token_info(self, token_usage: Dict) -> None:
        self.log.input_tokens = token_usage.get("prompt_tokens") or token_usage.get(
            "input_tokens"
        )
        self.log.output_tokens = token_usage.get(
            "completion_tokens"
        ) or token_usage.get("output_tokens")
        self.log.total_tokens = token_usage.get("total_tokens")

    def set_agent_output(
        self, agent_output: Union[str, BaseModel, List[float]]
    ) -> None:
        self.log.agent_output = agent_output
