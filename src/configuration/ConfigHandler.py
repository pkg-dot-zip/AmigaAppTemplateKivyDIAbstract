from configuration.IConfigHandler import IConfigHandler
from kivy.config import Config  # noreorder # noqa: E402

from logger.ILogger import ILogger

class ConfigHandler(IConfigHandler):
    def __init__(self, logger: ILogger):
        super().__init__()
        self.logger = logger

    def apply_config(self):
        self.__apply_kivy()
        self.__apply_modules()
        self.__apply_graphics()
        self.__apply_input()
        self.__apply_post_proc()
        self.__apply_widgets()

    def __apply_modules(self):
        """Adds all needed Kivy modules."""
        self.logger.info("Applying modules configuration.")
        pass

    def __apply_graphics(self):
        """Applies all Kivy settings under the graphics setting."""
        self.logger.info("Applying graphics configuration.")
        Config.set("graphics", "resizable", False)
        Config.set("graphics", "width", "1280")
        Config.set("graphics", "height", "800")
        Config.set("graphics", "fullscreen", "false")

    def __apply_kivy(self):
        """Applies all Kivy settings under the self-named Kivy setting."""
        # Logger settings first (for obvious reasons).
        Config.set("kivy", "log_enable", True)
        Config.set("kivy", "log_dir", "dev_logs")
        Config.set("kivy", "log_name", "kivy_%y-%m-%d_%_.txt")
        Config.set("kivy", "log_maxfiles", 100)

        self.logger.info("Applying kivy configuration.")
        Config.set("kivy", "keyboard_mode", "systemanddock")

    def __apply_input(self):
        """Applies all Kivy settings under the input setting."""
        self.logger.info("Applying input configuration.")
        Config.set("input", "mouse", "mouse,disable_on_activity")

    def __apply_post_proc(self):
        """Applies all Kivy settings under the postproc setting."""
        self.logger.info("Applying post processing configuration.")
        pass

    def __apply_widgets(self):
        """Applies all Kivy settings under the widgets setting."""
        self.logger.info("Applying widgets configuration.")
        pass