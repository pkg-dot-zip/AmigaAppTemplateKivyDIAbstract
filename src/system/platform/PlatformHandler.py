import getpass
from pathlib import Path
from typing import Optional

from system.operatingsystem.EOperatingSystem import EOperatingSystem
from system.operatingsystem.IOperatingSystemHandler import IOperatingSystemHandler
from system.platform.EPlatform import EPlatform
from system.platform.IPlatformHandler import IPlatformHandler


class PlatformHandler(IPlatformHandler):
    platform: Optional[EPlatform] = None # Cached retrieved current platform. Can obviously never change mid run, hence we cache it :)

    def __init__(self, operating_system_handler: IOperatingSystemHandler):
        self.operating_system_handler = operating_system_handler

    def get_current(self) -> EPlatform:
        # If already retrieved return already found result.
        if self.platform is not None:
            return self.platform

        # Else find platform.
        # First we check if we are NOT on Linux, since that would mean we are definitely not on the robot.
        if self.operating_system_handler.get_current() is not EOperatingSystem.LINUX:
            return EPlatform.COMPUTER

        # If we are on Linux, we have to do some more checks.
        username = getpass.getuser()
        if username.startswith("farm-ng") or username == 'adminfarmng': # By default, all users on the robot start with farm-ng.
            # Then we look for the image folder which should be unique to robots just to make sure we are on one.
            if Path('/farm_ng_image').exists() and Path('/farm_ng_image').is_dir(): # Check both cause in history this was issue in pathlib.
                return EPlatform.ROBOT

        # In all other cases we are NOT on the robot.
        return EPlatform.COMPUTER