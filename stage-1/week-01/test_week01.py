"""Tests for week 1. Read them, but don't change them."""

import pytest

from week01 import (
    average_order_value,
    clean_region,
    growth_label,
    growth_report,
    percent_change,
    revenue_summary,
)


def test_average_order_value():
    assert average_order_value(500, 4) == pytest.approx(125.0)
    assert average_order_value(10, 4) == pytest.approx(2.5)


def test_clean_region():
    assert clean_region("  north EAST ") == "North East"
    assert clean_region("South") == "South"


def test_revenue_summary():
    assert revenue_summary("North", 1234.5) == "North: $1,234.50"
    assert revenue_summary("West", 2000000) == "West: $2,000,000.00"


def test_percent_change():
    assert percent_change(100, 125) == pytest.approx(25.0)
    assert percent_change(200, 150) == pytest.approx(-25.0)
    assert percent_change(80, 80) == pytest.approx(0)


def test_percent_change_from_zero():
    # The first check stops an unfinished function from passing by accident.
    assert percent_change(50, 100) == pytest.approx(100.0)
    assert percent_change(0, 50) is None


def test_growth_label():
    assert growth_label(None) == "no data"
    assert growth_label(25) == "strong growth"
    assert growth_label(10) == "strong growth"
    assert growth_label(9.9) == "growth"
    assert growth_label(0) == "flat"
    assert growth_label(-3) == "decline"


def test_growth_report():
    assert growth_report(" north ", 100, 125) == "North: strong growth"
    assert growth_report("south", 0, 50) == "South: no data"
    assert growth_report("EAST", 100, 90) == "East: decline"
