import asyncio
from system.threading.IThreadHandler import IThreadHandler


class ThreadHandler(IThreadHandler):
    async def sleep(self, delay: float) -> None:
        await asyncio.sleep(delay)