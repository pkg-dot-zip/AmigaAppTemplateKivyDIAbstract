from abc import ABC, abstractmethod

from system.operatingsystem.EOperatingSystem import EOperatingSystem


class IOperatingSystemHandler(ABC):

    @abstractmethod
    def get_current(self) -> EOperatingSystem:
        """Returns the OS we are currently running on."""
        pass

    @abstractmethod
    def is_mobile(self) -> bool:
        """Returns True if on a mobile platform, False otherwise."""
        pass

    @abstractmethod
    def is_desktop(self) -> bool:
        """Returns True if on a non-mobile computer, such as a desktop or laptop (or any other peripheral supporting device), False otherwise."""
        pass