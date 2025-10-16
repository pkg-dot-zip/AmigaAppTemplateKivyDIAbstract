import threading
from abc import ABC, abstractmethod

from app.KivyHandler import KivyHandler
from system.threading.IThreadHandler import IThreadHandler
from tasks.ITask import ITask


class BaseTask(ITask, ABC):
    next_id = 0
    _lock = threading.Lock()

    def __init__(self, thread_handler: IThreadHandler):
        self.thread_handler = thread_handler

        with BaseTask._lock:
            self._id = BaseTask.next_id
            BaseTask.next_id += 1

    async def run(self) -> None:
        while KivyHandler().get_kivy_app().root is None:
            await self.thread_handler.sleep(0.01)

        while True:
            if self.can_run():
                await self.act()


    @property
    def id(self) -> int:
        return self._id

    @abstractmethod
    def can_run(self) -> bool:
        """
        Returns True if this task is allowed to execute, False otherwise.
        """
        pass

    @abstractmethod
    async def act(self) -> None:
        """
        The code you want to execute in this task. Conditions should be put in the can_run() method.
        This act() method is responsible for sleeping an appropriate amount of time. Sleeping is mandatory.
        """
        pass