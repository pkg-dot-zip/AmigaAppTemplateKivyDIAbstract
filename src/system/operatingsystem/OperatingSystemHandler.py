import sys
from typing import Optional

from logger.ILogger import ILogger
from system.operatingsystem.EOperatingSystem import EOperatingSystem
from system.operatingsystem.IOperatingSystemHandler import IOperatingSystemHandler


class OperatingSystemHandler(IOperatingSystemHandler):
    operating_system: Optional[EOperatingSystem] = None # Cached retrieved current OS. Can obviously never change mid run, hence we cache it :)

    def __init__(self, logger: ILogger):
        self.logger = logger

    def get_current(self) -> EOperatingSystem:
        # If already retrieved return already found result.
        if self.operating_system is not None:
            return self.operating_system

        # Else find OS.
        if sys.platform.startswith('freebsd'):
            self.operating_system = EOperatingSystem.BSD
        elif sys.platform.startswith('linux'):
            self.operating_system = EOperatingSystem.LINUX
        elif sys.platform.startswith('darwin'):
            self.operating_system = EOperatingSystem.OSX
        elif sys.platform.startswith('ios'):
            self.operating_system = EOperatingSystem.IOS
        elif sys.platform.startswith('win32') | sys.platform.startswith('cygwin') | sys.platform.startswith('nt'):
            self.operating_system = EOperatingSystem.WINDOWS
        elif hasattr(sys, 'getandroidapilevel'): # Works from Python 3.7.
            self.operating_system = EOperatingSystem.ANDROID
        else:
            raise NotImplementedError('Operating system not supported')

        self.logger.info("Found OS: {}".format(self.operating_system))
        return self.operating_system

    def is_mobile(self) -> bool:
        assert isinstance(self.operating_system, EOperatingSystem)

        if self.operating_system == EOperatingSystem.ANDROID:
            return True
        if self.operating_system == EOperatingSystem.IOS:
            return True
        else:
            return False

    def is_desktop(self) -> bool:
        assert isinstance(self.operating_system, EOperatingSystem)
        return not self.is_mobile()