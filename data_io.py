"""data_io.py

Data loading, report output, plotting and the log_call decorator.
Authors: Jennifer Salto, Reza Jangi, Bilal Anwar
Course: AAI/CPE/EE 551
Date: December 2026
"""

import csv
import time
from datetime import datetime
from functools import wraps

import matplotlib
matplotlib.use("Agg")  # save charts without needing a display
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Circle

from weather import DustReading

COLUMNS = ("sol", "optical_depth", "pressure", "temperature")


def log_call(func):
    """Print when a function runs and how long it takes."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"[log] {func.__name__} took {time.perf_counter() - start:.3f}s")
        return result
    return wrapper


def stream_readings(path, chunk_size=50):
    """Generator: yield validated readings, reading the CSV in small chunks."""
    last_sol = None
    for chunk in pd.read_csv(path, chunksize=chunk_size):
        missing = set(COLUMNS) - set(chunk.columns)
        if missing:
            raise ValueError(f"Missing columns: {', '.join(sorted(missing))}")
        values = chunk[list(COLUMNS)].apply(pd.to_numeric, errors="coerce")
        if values.isna().any().any():
            raise ValueError("Data has missing or non-numeric values.")
        if (values["optical_depth"] < 0).any():
            raise ValueError("Optical depth cannot be negative.")
        for row in values.itertuples(index=False):
            if last_sol is not None and row.sol <= last_sol:
                raise ValueError("Sols must be unique and in increasing order.")
            last_sol = row.sol
            yield DustReading(int(row.sol), row.optical_depth,
                              row.pressure, row.temperature)


@log_call
def load_data(path):
    """Read and validate the whole dataset into a list of readings."""
    return list(stream_readings(path))


@log_call
def save_report(path, results):
    """Write the current status, forecast and warnings to a CSV report."""
    with open(path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["generated", datetime.now().isoformat(timespec="seconds")])
        writer.writerow(["current", results["current"]])
        writer.writerow(["average_optical_depth", f"{results['average']:.3f}"])
        writer.writerow(["trend", results["trend"]])
        writer.writerow([])
        writer.writerow(["sol", "forecast_optical_depth", "warning"])
        for sol, depth in results["forecast"]:
            warning = "Storm warning" if depth >= results["threshold"] else ""
            writer.writerow([sol, f"{depth:.3f}", warning])


@log_call
def plot_depth(path, readings, forecast, threshold):
    """Save a Mars-style dashboard with observed history and forecast."""
    fig = plt.figure(figsize=(10, 8), facecolor="#090d1f")
    grid = fig.add_gridspec(2, 1, height_ratios=(2.2, 1.25), hspace=0.25)
    planet_ax = fig.add_subplot(grid[0])
    chart_ax = fig.add_subplot(grid[1])

    planet_ax.set_facecolor("#090d1f")
    planet_ax.set_xlim(-1.25, 1.25)
    planet_ax.set_ylim(-1.25, 1.25)
    planet_ax.set_aspect("equal")
    planet_ax.axis("off")

    planet_ax.text(
        0, 1.08, "Martian dust storm predictor",
        ha="center", va="center", fontsize=20, fontweight="bold", color="#e8eaf2",
    )
    planet_ax.text(
        0, 0.98, "Dust optical depth forecast",
        ha="center", va="center", fontsize=10, color="#7d8299",
    )

    planet_ax.add_patch(Circle((0, 0), 0.72, facecolor="#b55a3b",
                               edgecolor="none", alpha=0.96))
    planet_ax.add_patch(Circle((-0.16, 0.10), 0.72, facecolor="#cf6a45",
                               edgecolor="none", alpha=0.25))

    import random
    random.seed(429)
    for _ in range(38):
        angle = random.uniform(0, 2 * 3.14159)
        radius = random.uniform(0.05, 0.62)
        x = radius * (1 if random.random() > 0.5 else -1) * abs(__import__("math").cos(angle))
        y = radius * abs(__import__("math").sin(angle))
        planet_ax.scatter(x, y, s=random.uniform(3, 18),
                          color="#f6d3a6", alpha=random.uniform(0.35, 0.95),
                          linewidths=0)

    observed_sols = [r.sol for r in readings]
    observed_depths = [r.optical_depth for r in readings]
    forecast_sols = [sol for sol, _ in forecast]
    forecast_depths = [depth for _, depth in forecast]

    chart_ax.set_facecolor("#090d1f")
    chart_ax.plot(observed_sols, observed_depths, color="#f5a623",
                 linewidth=2.5)
    chart_ax.plot(observed_sols[-1:] + forecast_sols,
                  observed_depths[-1:] + forecast_depths,
                  color="#f5a623", linewidth=2.5)
    chart_ax.axhline(threshold, color="#ff4d55", linestyle="--",
                     linewidth=1.5)
    chart_ax.text(observed_sols[-1], threshold + 0.04,
                  "Storm warning", ha="left", va="bottom",
                  color="#ff4d55", fontsize=9)
    chart_ax.set_ylabel("Dust optical depth", color="#7d8299", loc="top")
    chart_ax.set_xlabel("")
    chart_ax.tick_params(colors="#4f5572")
    chart_ax.grid(False)
    for spine in chart_ax.spines.values():
        spine.set_visible(False)

    current = readings[-1]
    status = "Rising" if len(readings) > 1 and \
        readings[-1].optical_depth >= readings[-2].optical_depth else "Falling"
    first_warning = next(
        ((sol, depth) for sol, depth in forecast if depth >= threshold),
        None,
    )
    if first_warning:
        sol, _ = first_warning
        warning_text = f"Storm predicted around sol {sol}"
    else:
        warning_text = "No storm expected in forecast"

    fig.text(
        0.08, 0.02,
        f"Sol {current.sol}",
        fontsize=18, fontweight="bold", color="#e8eaf2",
    )
    fig.text(
        0.46, 0.02,
        f"Optical depth {current.optical_depth:.1f}",
        fontsize=12, color="#7d8299",
    )
    fig.text(
        0.88, 0.02,
        status,
        ha="right", fontsize=18, fontweight="bold", color="#f5a623",
    )
    fig.text(
        0.50, -0.01,
        warning_text,
        ha="center", va="top", fontsize=12, color="#ff4d55",
    )

    fig.savefig(path, dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)
