"""Offline tests for the scraper's table parsing. No network calls are made."""

from datetime import UTC, datetime

import pandas as pd
import pytest

from src import scrape

HTML = """
<h4>Figure 2. FOMC participants' assessments of appropriate monetary policy</h4>
<table>
  <thead><tr><th>Midpoint of target range</th><th>2025</th><th>2026</th></tr></thead>
  <tbody>
    <tr><th>3.5</th><td>2</td><td>1</td></tr>
    <tr><th>3.75</th><td>4</td><td> </td></tr>
  </tbody>
</table>
"""


@pytest.mark.component
def test_parse_source_url(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(scrape.utils, "get_url", lambda url: HTML)
    date = datetime(2025, 12, 10, tzinfo=UTC)
    df = scrape._parse_source_url("https://example.com/x.htm", date)
    assert list(df.columns) == ["midpoint", "2025", "2026", "date"]
    assert df["midpoint"].tolist() == ["3.5", "3.75"]
    assert df["2026"].iloc[0] == "1"
    assert pd.isna(df["2026"].iloc[1])
    assert (df["date"] == date).all()
