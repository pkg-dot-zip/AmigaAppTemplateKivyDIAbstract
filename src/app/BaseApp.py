import asyncio
from abc import abstractmethod, ABC
from typing import List

import kivy.app

from app.IApp import IApp
from configuration.IConfigHandler import IConfigHandler
from tasks.ITask import ITask


class BaseApp(IApp, ABC, kivy.app.App):
    def __init__(self, config_handler: IConfigHandler):
        super().__init__()
        self.async_tasks: List[asyncio.Task] = []
        self.tasks: List[ITask] = []
        self.config_handler = config_handler

    def add_task(self, task: ITask):
        """Adds a task to the task execution list."""
        self.tasks.append(task)

    def remove_task(self, task: ITask):
        """Removes a task from the task execution list. Must be done before task execution starts."""
        self.tasks.remove(task)

    @abstractmethod
    def init_tasks(self):
        """Initializes the task list by making the appropriate add_task() and remove_task() calls."""
        pass

    def init_config(self):
        """Calls the ConfigHandler to apply the correct configuration."""
        self.config_handler.apply_config()

    async def __run_tasks(self):
        """Starts executing the tasks. After this call has been made tasks can't be removed."""

        async def run_wrapper() -> None:
            # we don't actually need to set asyncio as the lib because it is
            # the default, but it doesn't hurt to be explicit
            await self.async_run(async_lib="asyncio")
            for task in self.async_tasks:
                task.cancel()

        for task in self.tasks:
            self.async_tasks.append(asyncio.ensure_future(task.run()))

        return await asyncio.gather(run_wrapper(), *self.async_tasks)

    def run(self) -> None:
        self.init_config()
        self.init_tasks()

        loop = asyncio.get_event_loop()
        try:
            loop.run_until_complete(self.__run_tasks())
        except asyncio.CancelledError:
            pass
        loop.close()
