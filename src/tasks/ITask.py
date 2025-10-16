from abc import ABC, abstractmethod


class ITask(ABC):
    @abstractmethod
    async def run(self) -> None:
        """
        Async method that calls the code from this task. Execution conditions depend on the task implementation.
        This is meant to be called in a while-True loop.
        """
        pass

    @property
    @abstractmethod
    def id(self) -> int:
        """
        Returns an integer unique to all other instances of tasks.
        """
        pass

    @property
    @abstractmethod
    def name(self) -> str:
        """
        Returns a readable name of this task.
        """
        pass