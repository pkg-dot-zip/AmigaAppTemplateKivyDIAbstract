from lagom import Container, Singleton

from app.App import App
from app.IApp import IApp
from app.IKivyHandler import IKivyHandler
from app.KivyHandler import KivyHandler
from configuration.ConfigHandler import ConfigHandler
from configuration.IConfigHandler import IConfigHandler
from logger.ILogger import ILogger
from logger.Logger import Logger
from system.operatingsystem.IOperatingSystemHandler import IOperatingSystemHandler
from system.operatingsystem.OperatingSystemHandler import OperatingSystemHandler
from system.platform.IPlatformHandler import IPlatformHandler
from system.platform.PlatformHandler import PlatformHandler
from system.threading.IThreadHandler import IThreadHandler
from system.threading.ThreadHandler import ThreadHandler


class DIContainer:
    @staticmethod
    def build_container() -> Container:
        """Builds the container containing the dependencies. This is our DI method."""
        container = Container()
        container[IConfigHandler] = Singleton(ConfigHandler)
        container[IKivyHandler] = Singleton(KivyHandler)
        container[ILogger] = Singleton(Logger)
        container[IApp] = Singleton(App)
        container[IOperatingSystemHandler] = Singleton(OperatingSystemHandler)
        container[IThreadHandler] = Singleton(ThreadHandler)
        container[IPlatformHandler] = Singleton(PlatformHandler)
        return container
