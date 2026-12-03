"""Tests of the CSV export."""

import csv

from annunciator.events import Event
from annunciator.report import export_csv


def test_csv_cells_cannot_start_a_formula(tmp_path):
    path = tmp_path / "events.csv"
    events = [
        Event("WARNING", '=HYPERLINK("http://example.com","open")', logger="@demo"),
        Event("INFO", "The pressure is normal."),
    ]
    assert export_csv(events, path) == 2
    with path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert rows[0]["message"] == '\'=HYPERLINK("http://example.com","open")'
    assert rows[0]["logger"] == "'@demo"
    assert rows[1]["message"] == "The pressure is normal."


def test_new_code_without_catalogue_format_is_not_a_regression():
    from annunciator.report import compare_runs

    first = [Event("INFO", "start")]
    assert not compare_runs(first, first + [Event("INFO", "b", code="DB-TIMEOUT")]).regression
    assert compare_runs(first, first + [Event("WARNING", "w", code="APP-W-0001")]).regression


def test_select_events_accepts_a_time_without_a_time_zone():
    import datetime as dt

    from annunciator.report import select_events

    event = Event("INFO", "a", timestamp=dt.datetime(2026, 12, 2, tzinfo=dt.timezone.utc))
    assert list(select_events([event], since=dt.datetime(2026, 12, 1))) == [event]
    assert list(select_events([event], until=dt.datetime(2026, 12, 1))) == []
