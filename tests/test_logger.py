import pytest
from logger import Logger


def test_singleton_behaviour():
    logger1 = Logger()
    logger2 = Logger()

    assert logger1 is logger2  # should be the same instance


def test_logging_messages():
    logger1 = Logger()
    logger1.logs.clear()
    logger1.log("test log")
    assert logger1.show_logs()[0] == "test log"
