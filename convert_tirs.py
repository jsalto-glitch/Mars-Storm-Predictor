"""convert_tirs.py

Convert the Smith MEDA/TIRS total aerosol file to our CSV format.
Authors: Jennifer Salto, Reza Jangi, Bilal Anwar
Course: AAI/CPE/EE 551
Date: December 2026

Usage: python convert_tirs.py <downloaded file> [output.csv]
"""
import sys

import pandas as pd


def convert(source, target="mars_data.csv"):
    """Keep sol, depth, surface temperature and pressure, averaged per sol."""
    raw = pd.read_csv(source, sep=r"\s+", header=None, usecols=[0, 3, 5, 6],
                      names=range(8), engine="python")
    raw.columns = ["sol", "optical_depth", "temperature", "pressure"]
    data = raw.apply(pd.to_numeric, errors="coerce").dropna()  # drops header text
    data = data[(data["optical_depth"] >= 0) & (data["pressure"] > 0)]
    daily = data.groupby("sol", as_index=False).mean()
    daily["sol"] = daily["sol"].astype(int)
    daily.to_csv(target, index=False)
    print(f"Wrote {len(daily)} sols to {target}")


if __name__ == "__main__":
    convert(*sys.argv[1:3])
