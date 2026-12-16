"""forecast.py

Trend and short-term forecast of dust optical depth.
Authors: Jennifer Salto, Reza Jangi, Bilal Anwar
Course: AAI/CPE/EE 551
Date: December 2026
"""

import numpy as np


def fit_line(readings, window=10):
    """Fit a straight line to the most recent readings; return (slope, intercept)."""
    if len(readings) < 2 or window < 2:
        raise ValueError("Need at least two readings and a window of 2 or more.")
    recent = readings[-window:]
    return np.polyfit([r.sol for r in recent],
                      [r.optical_depth for r in recent], 1)


def forecast_optical_depth(readings, horizon=5, window=10):
    """Return a list of (sol, predicted depth) tuples for upcoming sols."""
    slope, intercept = fit_line(readings, window)
    predictions = []
    sol = readings[-1].sol
    while len(predictions) < horizon:
        sol += 1
        # Optical depth is physically never below zero
        predictions.append((sol, max(0.0, float(slope * sol + intercept))))
    return predictions


def describe_trend(readings, window=10, tolerance=0.005):
    """Return Rising, Steady or Falling from the slope (depth per sol)."""
    slope, _ = fit_line(readings, window)
    if slope > tolerance:
        return "Rising"
    if slope < -tolerance:
        return "Falling"
    return "Steady"
