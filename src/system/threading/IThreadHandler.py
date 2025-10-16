from abc import ABC, abstractmethod

class IThreadHandler(ABC):
    @abstractmethod
    async def sleep(self, delay: float) -> None:
        """
        :param delay: Time in seconds to sleep
        """
        pass