import inspect
import functools
from typing import get_type_hints, get_args, get_origin, Annotated, Callable, Type

from fastapi.params import Depends
from mcp.server.fastmcp import FastMCP

from .app_context import AppContext


def _is_autowired(hint) -> bool:
    return get_origin(hint) is Annotated and any(isinstance(m, Depends) for m in get_args(hint)[1:])


def mcp_tool(mcp_server: FastMCP):
    """
    Decorator that registers a function as an MCP tool and auto-injects Autowired dependencies.

    Autowired[T] parameters are stripped from the tool schema (invisible to the LLM)
    and injected from AppContext at call time — mirroring how Autowired works in routers.

    Usage:
        @mcp_tool(mcp)
        async def find_module(query: str, use_case: Autowired[FindModuleUseCase]) -> dict:
            ...
    """

    def decorator(func: Callable) -> Callable:
        hints = get_type_hints(func, include_extras=True)
        sig = inspect.signature(func)

        autowired: dict[str, Type] = {}
        clean_params: list[inspect.Parameter] = []

        for name, param in sig.parameters.items():
            hint = hints.get(name)
            if hint and _is_autowired(hint):
                autowired[name] = get_args(hint)[0]
            else:
                clean_params.append(param)

        @functools.wraps(func)
        async def wrapper(**kwargs):
            for name, service_type in autowired.items():
                kwargs[name] = AppContext.get(service_type)
            return await func(**kwargs)

        wrapper.__signature__ = sig.replace(parameters=clean_params)

        return mcp_server.tool()(wrapper)

    return decorator
