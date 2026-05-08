import structlog
import functools
import time
from typing import Callable, Any

structlog.configure(
    processors=[
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.stdlib.add_log_level,
        structlog.processors.StackInfoRenderer(),
        structlog.dev.ConsoleRenderer()
    ]
)

logger = structlog.get_logger()

def log_aspect(operation: str = ""):
    """
    Aspect-oriented logging decorator.
    Logs method entry, exit, duration, and any exception automatically.
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        async def async_wrapper(*args, **kwargs) -> Any:
            op = operation or func.__qualname__
            log = logger.bind(operation=op)
            log.info("started")
            start = time.perf_counter()
            try:
                result = await func(*args, **kwargs)
                duration_ms = round((time.perf_counter() - start) * 1000, 2)
                log.info("completed", duration_ms=duration_ms)
                return result
            except Exception as exc:
                duration_ms = round((time.perf_counter() - start) * 1000, 2)
                log.error("failed", error=str(exc), duration_ms=duration_ms)
                raise

        @functools.wraps(func)
        def sync_wrapper(*args, **kwargs) -> Any:
            op = operation or func.__qualname__
            log = logger.bind(operation=op)
            log.info("started")
            start = time.perf_counter()
            try:
                result = func(*args, **kwargs)
                duration_ms = round((time.perf_counter() - start) * 1000, 2)
                log.info("completed", duration_ms=duration_ms)
                return result
            except Exception as exc:
                duration_ms = round((time.perf_counter() - start) * 1000, 2)
                log.error("failed", error=str(exc), duration_ms=duration_ms)
                raise

        import asyncio
        return async_wrapper if asyncio.iscoroutinefunction(func) else sync_wrapper
    return decorator