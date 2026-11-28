"""Format durations given in whole seconds."""


def format_duration(seconds):
    """Return ``seconds`` as ``H:MM:SS`` with unbounded hours.

    Raises TypeError for non-integers (including bool) and ValueError for
    negative integers.
    """
    if not isinstance(seconds, int) or isinstance(seconds, bool):
        raise TypeError("seconds must be an integer")
    if seconds < 0:
        raise ValueError("seconds must not be negative")
    minutes, secs = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours}:{minutes:02d}:{secs:02d}"
