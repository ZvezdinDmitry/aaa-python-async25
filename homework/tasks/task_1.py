import asyncio
from asyncio import Task
from typing import Any, Callable, Coroutine


async def await_my_func(f: Callable[..., Coroutine] | Task | Coroutine) -> Any:
    # На вход приходит одна из стадий жизненного цикла корутины, необходимо вернуть результат
    # её выполнения.

    if isinstance(f, Callable):
        coro = f()
        task = asyncio.create_task(coro)
    elif isinstance(f, Task):
        task = f
    elif isinstance(f, Coroutine):
        task = asyncio.create_task(f)
    else:
        raise ValueError("invalid argument")

    return await task
