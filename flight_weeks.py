"""UTC ISO-week keys used by the GitHub flight history."""
from datetime import datetime, timezone
import re


def get_iso_week(dt_str=None, *, now=None):
    dt = now or datetime.now(timezone.utc)
    if dt_str:
        try:
            dt = datetime.fromisoformat(dt_str.replace("Z", "+00:00"))
        except (ValueError, TypeError, AttributeError):
            pass
    dt = dt.replace(tzinfo=timezone.utc) if dt.tzinfo is None else dt.astimezone(timezone.utc)
    year, week, _ = dt.isocalendar()
    return f"{year}-W{week:02d}"


def sync_week_start(argument=None, *, now=None):
    now = now or datetime.now(timezone.utc)
    now = now.replace(tzinfo=timezone.utc) if now.tzinfo is None else now.astimezone(timezone.utc)
    year, week, _ = now.isocalendar()
    if argument is not None:
        if argument.isdigit():
            week = int(argument)
        else:
            match = re.fullmatch(r"(\d{4})-W(\d{2})", argument.upper())
            if not match:
                raise ValueError("Expected week number or YYYY-Www")
            year, week = map(int, match.groups())
    return datetime.fromisocalendar(year, week, 1).replace(tzinfo=timezone.utc)
