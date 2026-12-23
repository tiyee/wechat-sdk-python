"""Coordinate token refreshes across threads and event loops sharing a store."""

import asyncio
from concurrent.futures import Future
from threading import Lock
from typing import Optional


class RefreshLock:
    """协调线程和异步任务对同一凭据的刷新."""

    def __init__(self):
        """创建保护刷新任务的互斥锁."""
        self._guard = Lock()
        self._owner: Optional[Future] = None

    def _acquire_or_wait(self):
        """尝试取得刷新锁，已有刷新任务时返回其完成信号.

        Returns:
            已有刷新任务的 Future，取得锁时为 None。
        """
        with self._guard:
            if self._owner is None:
                self._owner = Future()
                return None
            return self._owner

    def __enter__(self):
        """等待当前刷新结束并取得刷新锁."""
        while (owner := self._acquire_or_wait()) is not None:
            owner.result()

    async def __aenter__(self):
        """等待当前刷新结束并取得刷新锁."""
        while (owner := self._acquire_or_wait()) is not None:
            await asyncio.shield(asyncio.wrap_future(owner))

    def __exit__(self, *args):
        """释放刷新锁并通知等待者.

        Args:
            *args: 退出上下文时的异常类型、异常实例和回溯信息。
        """
        with self._guard:
            owner, self._owner = self._owner, None
        owner.set_result(None)

    async def __aexit__(self, *args):
        """释放刷新锁并通知等待者.

        Args:
            *args: 退出上下文时的异常类型、异常实例和回溯信息。
        """
        self.__exit__(*args)
