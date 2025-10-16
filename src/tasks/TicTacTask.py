from app.KivyHandler import KivyHandler
from logger.Logger import Logger
from system.operatingsystem.OperatingSystemHandler import OperatingSystemHandler
from system.platform.PlatformHandler import PlatformHandler
from system.threading.IThreadHandler import IThreadHandler
from tasks.BaseTask import BaseTask


class TicTacTask(BaseTask):
    @property
    def name(self) -> str:
        return "TicTacTask"

    def __init__(self, thread_handler: IThreadHandler):
        super().__init__(thread_handler)
        self.counter = 0


    def can_run(self) -> bool:
        return True

    async def act(self) -> None:
        await self.thread_handler.sleep(1.0)

        self.counter = self.counter + 1

        if KivyHandler().get_kivy_app().root:
            KivyHandler().get_kivy_app().root.ids.counter_label.text = (
                f"{'Tic' if self.counter % 2 == 0 else 'Tac'}: {self.counter}"
            )
