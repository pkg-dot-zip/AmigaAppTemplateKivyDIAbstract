import pytest

from logger.Logger import Logger


class TestLogger:
    #region valid_message

    message_list = ["valid message.", "This is something that is logged!", "{} is a number".format(5)]

    def test_info_message_is_valid(self):
        for message in self.message_list:
            Logger().info(message)

    def test_debug_message_is_valid(self):
        for message in self.message_list:
            Logger().debug(message)

    def test_error_message_is_valid(self):
        for message in self.message_list:
            Logger().error(message)

    def test_warning_message_is_valid(self):
        for message in self.message_list:
            Logger().warning(message)

    def test_critical_message_is_valid(self):
        for message in self.message_list:
            Logger().critical(message)

    #endregion

    # region empty_message

    def test_info_message_is_empty_raises_value_error(self):
        with pytest.raises(ValueError):
            Logger().info("")

    def test_debug_message_is_empty_raises_value_error(self):
        with pytest.raises(ValueError):
            Logger().debug("")

    def test_error_message_is_empty_raises_value_error(self):
        with pytest.raises(ValueError):
            Logger().error("")

    def test_critical_message_is_empty_raises_value_error(self):
        with pytest.raises(ValueError):
            Logger().critical("")

    def test_warning_message_is_empty_raises_value_error(self):
        with pytest.raises(ValueError):
            Logger().warning("")

    # endregion
