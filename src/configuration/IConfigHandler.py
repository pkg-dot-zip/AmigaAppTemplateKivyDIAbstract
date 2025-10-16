from abc import ABC, abstractmethod

class IConfigHandler(ABC):
    @abstractmethod
    def apply_config(self):
        """Applies all Kivy configuration settings. Must be called before other Kivy code is run."""
        pass