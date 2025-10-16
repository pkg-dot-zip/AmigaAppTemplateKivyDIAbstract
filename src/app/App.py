from kivy.lang import Builder

from app.BaseApp import BaseApp
from configuration.IConfigHandler import IConfigHandler
from system.threading.IThreadHandler import IThreadHandler
from tasks.TicTacTask import TicTacTask


class App(BaseApp):
    def __init__(self, config_handler: IConfigHandler, thread_handler: IThreadHandler):
        super().__init__(config_handler)
        self.thread_handler = thread_handler

    def init_tasks(self):
        self.add_task(TicTacTask(self.thread_handler))

    def build(self):
        return Builder.load_file("res/main.kv")

    def on_exit_btn(self) -> None:
        """Kills the running kivy application."""
        App.get_running_app().stop()