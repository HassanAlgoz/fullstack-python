from datetime import datetime

from utils import (
    can_book,
    confirmation_message,
    format_datetime_local,
    is_valid_datetime_text,
    parse_datetime,
)


def test_parse_and_format_roundtrip():
    assert parse_datetime("2014-04-04T09:30") == datetime(2014, 4, 4, 9, 30)
    assert format_datetime_local(datetime(2014, 4, 4, 9, 30)) == "2014-04-04T09:30"


def test_is_valid_datetime_text():
    assert is_valid_datetime_text("2014-04-04T09:30")
    assert not is_valid_datetime_text("04.04.2014")
    assert not is_valid_datetime_text("2014-04-04")
    assert not is_valid_datetime_text("xx")


def test_can_book_one_way():
    assert can_book("one-way", "2014-04-04T09:30", "")
    assert not can_book("one-way", "bad", "")


def test_can_book_return():
    assert can_book("return", "2014-04-04T09:30", "2014-04-05T09:30")
    assert can_book("return", "2014-04-04T09:30", "2014-04-04T09:30")
    assert not can_book("return", "2014-04-04T09:30", "2014-04-04T08:00")
    assert not can_book("return", "2014-04-04T09:30", "bad")


def test_confirmation_message():
    assert confirmation_message("one-way", "2014-04-04T09:30", "") == (
        "حُجزت رحلة ذهاب فقط في 2014-04-04 09:30."
    )
    assert confirmation_message(
        "return", "2014-04-04T09:30", "2014-04-10T18:00"
    ) == ("حُجزت رحلة ذهاب وعودة من 2014-04-04 09:30 إلى 2014-04-10 18:00.")
