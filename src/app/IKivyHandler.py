from abc import ABC, abstractmethod


class IKivyHandler(ABC):
    @abstractmethod
    def get_kivy_app(self):
        """Returns the currently running Kivy app."""
        pass