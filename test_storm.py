"""test_storm.py

Pytest tests for the two error scenarios and the forecast.
Authors: Jennifer Salto, Reza Jangi, Bilal Anwar
Course: AAI/CPE/EE 551
Date: December 2026
"""

import pytest

from data_io import load_data
from forecast import forecast_optical_depth
from weather import DustReading


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        load_data("does_not_exist.csv")


def test_negative_optical_depth(tmp_path):
    bad = tmp_path / "bad.csv"
    bad.write_text("sol,optical_depth,pressure,temperature\n1,-0.5,7.4,250\n")
    with pytest.raises(ValueError):
        load_data(bad)


def test_forecast_follows_line():
    readings = [DustReading(s, 0.1 * s, 7.4, 250) for s in range(1, 6)]
    sol, depth = forecast_optical_depth(readings, horizon=1)[0]
    assert sol == 6
    assert depth == pytest.approx(0.6)
