import pytest

from logger.Logger import Logger
from system.threading.IThreadHandler import IThreadHandler
from tasks.BaseTask import BaseTask


class TestTask:

    class TaskUsedForTesting(BaseTask):

        def can_run(self) -> bool:
            return True

        async def act(self) -> None:
            pass

        @property
        def name(self) -> str:
            return "task used for unit tests"

    class ThreadHandlerMock(IThreadHandler):
        async def sleep(self, delay: float) -> None:
            pass

    #region unique_ids

    def test_task_id_is_unique(self):
        task1 = TestTask.TaskUsedForTesting(TestTask.ThreadHandlerMock())
        task2 = TestTask.TaskUsedForTesting(TestTask.ThreadHandlerMock())
        assert task1.id != task2.id

    def test_task_id_is_sequential(self):
        task1 = TestTask.TaskUsedForTesting(TestTask.ThreadHandlerMock())
        task2 = TestTask.TaskUsedForTesting(TestTask.ThreadHandlerMock())
        task3 = TestTask.TaskUsedForTesting(TestTask.ThreadHandlerMock())
        task4 = TestTask.TaskUsedForTesting(TestTask.ThreadHandlerMock())
        assert task1.id < task2.id
        assert task2.id < task3.id
        assert task3.id < task4.id

    #endregion

