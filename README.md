# Mars Storm Predictor

Forecasts Martian dust optical depth from daily weather data and issues a storm
warning when the forecast reaches a configurable threshold. It reports whether
conditions are rising, steady or falling, and saves a chart and a CSV report.

## Setup and Usage

    pip install -r requirements.txt
    python main.py                      # runs on sample_data.csv
    python main.py mars_data.csv --threshold 0.9 --horizon 7
    pytest

On Windows, use `py` in place of `python` if `python` is not recognized.

Options: `--threshold` (warning level, default 1.0), `--horizon` (sols to
forecast, default 5), `--window` (recent sols used for the trend, default 10).

Each run creates `report.csv` (forecast and warnings) and `optical_depth.png`
(chart with a dashed threshold line).

Alternatively, open `main.ipynb` in VS Code and choose **Run All**. The generated
dashboard is displayed inline in the notebook and saved as `storm_predictor.png`.

## Dashboard

![Mars storm predictor dashboard](storm_predictor.png)

## Data

`sample_data.csv` is made-up data for testing only. It is not NASA data.

For real data, download the total aerosol file from Michael Smith, "Perseverance
MEDA/TIRS dust and water ice retrievals",
https://data.mendeley.com/datasets/jb26sh4j57/1 (CC BY 4.0), then:

    python convert_tirs.py <downloaded file>
    python main.py mars_data.csv

Its optical depth is total aerosol (dust plus water ice clouds).

## Part 2 Components

1. Comprehension: list comprehension in `StormPredictor.sols_above_threshold()` (weather.py)
2. Built-in module: `statistics` (main.py), `csv` and `datetime` (data_io.py)
3. Generator: `stream_readings()` in data_io.py
4. Decorator: `@log_call` in data_io.py

## Tested Environment

- Operating system: Windows [10/11, from winver]
- Python: 3.14.7
- Jupyter kernel: [kernel name shown in VS Code, e.g. Python 3.14.7]
- Libraries: see requirements.txt (pytest 9.2.0)

Run steps (from the project folder):

    py -m pip install -r requirements.txt
    py main.py
    py -m pytest

Notebook: open `main.ipynb` in VS Code, select the kernel above, then choose **Run All**.

## Team

- Jennifer Salto: data loading, validation and error handling
- Reza Jangi: classes and forecasting logic
- Bilal Anwar: chart, report output and integration

## Watch video for live demo
https://youtu.be/alo3kbGOSA8
