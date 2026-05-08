import functools
from datetime import datetime
from inspect import isasyncgenfunction, iscoroutinefunction
from typing import Any, Callable

from be.common.autowired import AppContext
from be.common.loggers import get_logger
from be.common import TRACE_ID
from be.common import ClientPerformanceLogMapper
from be.common import ClientPerformanceLogModel
from be.common import ClientPerformanceLogRepository

from configs import TraceIDConfig

logger = get_logger(__name__)


def performance_logging(func: Callable) -> Callable:
    """
    Decorator to log performance metrics for client method calls (execution time)
    Works with both regular async methods and async generators.
    """

    @functools.wraps(func)
    async def async_wrapper(self, *args, **kwargs) -> Any:
        perf_log = ClientPerformanceLogModel(
            trace_id=TRACE_ID.get() or AppContext.get(TraceIDConfig).trace_id_default,
            client_name=self.service_name,
            base_url=self.base_url,
            resource=kwargs.get("resource", "") or "",
            http_method=kwargs.get("http_method", "UNKNOWN"),
            is_streaming=False,
            time_start=datetime.now(),
        )

        try:
            result = await func(self, *args, **kwargs)
            return result
        except Exception as e:
            perf_log.error = f"{type(e).__name__}: {str(e)}"
            raise
        finally:
            perf_log.time_finish = datetime.now()
            await _log_performance(perf_log)

    if not iscoroutinefunction(func):
        raise TypeError("`performance_logging` decorator only supports async methods")

    return async_wrapper


def streaming_performance_logging(func: Callable) -> Callable:
    """
    Decorator to log performance metrics for client method calls (execution time)

    Works with both regular async methods and async generators.
    """

    @functools.wraps(func)
    async def async_generator_wrapper(self, *args, **kwargs):
        perf_log = ClientPerformanceLogModel(
            trace_id=TRACE_ID.get() or TraceIDConfig().trace_id_default,
            client_name=self.service_name,
            base_url=self.base_url,
            resource=kwargs.get("resource", ""),
            http_method=kwargs.get("http_method", "UNKNOWN"),
            is_streaming=True,
            time_start=datetime.now(),
        )

        try:
            async for item in func(self, *args, **kwargs):
                yield item
        except Exception as e:
            perf_log.error = f"{type(e).__name__}: {str(e)}"
            raise
        finally:
            perf_log.time_finish = datetime.now()
            await _log_performance(perf_log)

    if not isasyncgenfunction(func):
        raise TypeError("`streaming_performance_logging` decorator only supports async methods")

    return async_generator_wrapper


async def _log_performance(
    log: ClientPerformanceLogModel,
) -> None:
    logger.info(f"Saving `{log.client_name}` client performance log in the database...")
    log_entity = ClientPerformanceLogMapper.from_model_to_entity(log)

    repository = AppContext.get(ClientPerformanceLogRepository)
    await repository.create_log(perf_log=log_entity)
    logger.info("Performance log successfully saved.")
