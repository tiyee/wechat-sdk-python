"""Coordinate token refreshes across threads and event loops sharing a store."""

import asyncio
from concurrent.futures import Future
from threading import Lock
from typing import Optional


class RefreshLock:
    def __init__(self):
        self._guard = Lock()
        self._owner: Optional[Future] = None

    def _acquire_or_wait(self):
        with self._guard:
            if self._owner is None:
                self._owner = Future()
                return None
            return self._owner

    def __enter__(self):
        while (owner := self._acquire_or_wait()) is not None:
            owner.result()

    async def __aenter__(self):
        while (owner := self._acquire_or_wait()) is not None:
            await asyncio.shield(asyncio.wrap_future(owner))

    def __exit__(self, *args):
        with self._guard:
            owner, self._owner = self._owner, None
        owner.set_result(None)

    async def __aexit__(self, *args):
        self.__exit__(*args)
