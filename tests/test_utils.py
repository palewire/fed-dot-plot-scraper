"""Offline tests for the scraper's helper functions."""

import pandas as pd
import pytest

from src import utils


@pytest.mark.unit
def test_parse_date():
    url = "https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20240320.htm"
    assert utils.parse_date(url) == pd.Timestamp("2024-03-20")


@pytest.mark.unit
def test_safestr_strips():
    assert utils.safestr("  1.5 ") == "1.5"


@pytest.mark.unit
def test_safestr_empty_is_none():
    assert utils.safestr("   ") is None
