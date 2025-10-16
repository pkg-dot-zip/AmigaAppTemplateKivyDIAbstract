from abc import ABC, abstractmethod


class IApp(ABC):
    @abstractmethod
    def run(self) -> None:
        """Starts the application."""
        pass