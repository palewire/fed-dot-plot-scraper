"""Utility functions."""

from __future__ import annotations

import re
from typing import TYPE_CHECKING

import pandas as pd
import requests

if TYPE_CHECKING:
    from datetime import datetime


def parse_date(url: str) -> datetime:
    """Parse the date from a source URL.

    Args:
        url: A Federal Reserve projection table URL ending in a date.

    Returns:
        The meeting date found at the end of the URL.

    Examples:
        >>> parse_date("https://x.gov/fomcprojtabl20240320.htm").year
        2024
    """
    s = re.split(r"fomcprojtabl", url)[1]
    s = s.replace(".htm", "")
    return pd.to_datetime(s[-8:])


def get_url(url: str) -> str:
    """Get the provided URL.

    Args:
        url: The address to download.

    Returns:
        The response body as text.

    Examples:
        >>> get_url("https://www.federalreserve.gov/")  # doctest: +SKIP
    """
    r = requests.get(url)
    assert r.ok
    return r.text


def safestr(ele: str) -> str | None:
    """Return a stripped string or None.

    Args:
        ele: The text to clean.

    Returns:
        The stripped text, or None if nothing is left.

    Examples:
        >>> safestr("  1.5 ")
        '1.5'
        >>> safestr("   ") is None
        True
    """
    return ele.strip() or None
