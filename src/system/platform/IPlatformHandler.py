from abc import ABC, abstractmethod

from system.platform.EPlatform import EPlatform


class IPlatformHandler(ABC):
    @abstractmethod
    def get_current(self) -> EPlatform:
        """Returns the Platform we are currently running on."""
        pass