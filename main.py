"""main.py

Run the Mars Storm Predictor.
Authors: Jennifer Salto, Reza Jangi, Bilal Anwar
Course: AAI/CPE/EE 551
Date: December 2026
"""

import argparse
import os
import sys
from pathlib import Path
from statistics import mean

from data_io import load_data, plot_depth, save_report
from forecast import describe_trend, forecast_optical_depth
from weather import StormPredictor


def main():
    """Load data, forecast, then print and save the results."""
    project_dir = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="Mars Storm Predictor")
    parser.add_argument("data", nargs="?", default=str(project_dir / "sample_data.csv"))
    parser.add_argument("--threshold", type=float, default=1.0)
    parser.add_argument("--horizon", type=int, default=5)
    parser.add_argument("--window", type=int, default=10)
    args = parser.parse_args()

    try:
        predictor = StormPredictor(load_data(args.data), args.threshold)
        predictor.classify()
        readings = predictor.readings
        forecast = forecast_optical_depth(readings, args.horizon, args.window)
        trend = describe_trend(readings, args.window)
    except FileNotFoundError:
        sys.exit(f"Error: data file '{args.data}' was not found.")
    except (OSError, ValueError) as error:
        sys.exit(f"Error: {error}")

    current = readings[-1]
    current.status = trend  # headline status uses the multi-sol trend
    results = {
        "current": str(current),
        "average": mean(r.optical_depth for r in readings),
        "trend": trend,
        "threshold": args.threshold,
        "forecast": forecast,
    }
    print(current)
    warnings = [sol for sol, depth in forecast if depth >= args.threshold]
    if current.optical_depth >= args.threshold or warnings:
        print(f"Storm warning! Forecast sols over threshold: {warnings}")
    else:
        print("No storm expected.")
    print(f"Past sols over threshold: {len(predictor.sols_above_threshold())}")

    save_report(project_dir / "report.csv", results)
    image_path = project_dir / "storm_predictor.png"
    plot_depth(image_path, readings, forecast, args.threshold)
    os.startfile(image_path)


if __name__ == "__main__":
    main()
