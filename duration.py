"""Format durations as H:MM:SS."""


def format_duration(seconds):
    """Return a nonnegative integer number of seconds as ``H:MM:SS``.

    Hours are unbounded; minutes and seconds use two digits.

    Raises:
        TypeError: if ``seconds`` is not an int (booleans are rejected).
        ValueError: if ``seconds`` is negative.
    """
    if isinstance(seconds, bool) or not isinstance(seconds, int):
        raise TypeError("seconds must be an integer")
    if seconds < 0:
        raise ValueError("seconds must be nonnegative")
    minutes, secs = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours}:{minutes:02d}:{secs:02d}"
