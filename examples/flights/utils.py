"""Datetime parsing and booking helpers for the Flight Booker demo."""

from __future__ import annotations

from datetime import datetime

# Value format of <input type="datetime-local"> (no seconds).
DATETIME_LOCAL = "%Y-%m-%dT%H:%M"
# Shown in confirmation messages.
DISPLAY_FORMAT = "%Y-%m-%d %H:%M"


def parse_datetime(text: str) -> datetime:
    """Parse a datetime-local value (YYYY-MM-DDTHH:MM).

    >>> parse_datetime("2014-04-04T09:30")
    datetime.datetime(2014, 4, 4, 9, 30)
    """
    return datetime.strptime(text.strip(), DATETIME_LOCAL)


def format_datetime_local(value: datetime) -> str:
    """Format for <input type="datetime-local">.

    >>> format_datetime_local(datetime(2014, 4, 4, 9, 30))
    '2014-04-04T09:30'
    """
    return value.strftime(DATETIME_LOCAL)


def format_display(value: datetime) -> str:
    """Human-readable datetime for confirmation text.

    >>> format_display(datetime(2014, 4, 4, 9, 30))
    '2014-04-04 09:30'
    """
    return value.strftime(DISPLAY_FORMAT)


def is_valid_datetime_text(text: str) -> bool:
    """Return True if text is a valid datetime-local value."""
    try:
        parse_datetime(text)
        return True
    except (TypeError, ValueError):
        return False


def can_book(flight_type: str, start_text: str, return_text: str) -> bool:
    """Whether the book button should be enabled given current fields.

    >>> can_book("one-way", "2014-04-04T09:30", "")
    True
    >>> can_book("return", "2014-04-04T09:30", "2014-04-04T08:00")
    False
    >>> can_book("return", "2014-04-04T09:30", "2014-04-05T09:30")
    True
    """
    if not is_valid_datetime_text(start_text):
        return False
    if flight_type == "one-way":
        return True
    if flight_type != "return":
        return False
    if not is_valid_datetime_text(return_text):
        return False
    return parse_datetime(return_text) >= parse_datetime(start_text)


def confirmation_message(flight_type: str, start_text: str, return_text: str) -> str:
    """Build the Arabic confirmation shown after a successful book.

    >>> confirmation_message("one-way", "2014-04-04T09:30", "")
    'حُجزت رحلة ذهاب فقط في 2014-04-04 09:30.'
    >>> confirmation_message("return", "2014-04-04T09:30", "2014-04-10T18:00")
    'حُجزت رحلة ذهاب وعودة من 2014-04-04 09:30 إلى 2014-04-10 18:00.'
    """
    if not can_book(flight_type, start_text, return_text):
        raise ValueError("البيانات غير صالحة للحجز")
    start_label = format_display(parse_datetime(start_text))
    if flight_type == "one-way":
        return f"حُجزت رحلة ذهاب فقط في {start_label}."
    return_label = format_display(parse_datetime(return_text))
    return f"حُجزت رحلة ذهاب وعودة من {start_label} إلى {return_label}."


def default_options() -> dict:
    """Seed payload for GET /api/options."""
    now = datetime.now().replace(second=0, microsecond=0)
    stamp = format_datetime_local(now)
    return {
        "flightTypes": [
            {"id": "one-way", "label": "ذهاب فقط"},
            {"id": "return", "label": "ذهاب وعودة"},
        ],
        "defaultType": "one-way",
        "defaultStart": stamp,
        "defaultReturn": stamp,
    }


if __name__ == "__main__":
    import doctest

    doctest.testmod()
