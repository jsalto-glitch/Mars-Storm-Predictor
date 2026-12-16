# Mars Storm Predictor

    pip install -r requirements.txt
    python main.py                      # runs on sample_data.csv
    python main.py mars_data.csv --threshold 0.9 --horizon 7
    pytest

**sample_data.csv is made-up data for testing.** Do not present it as NASA data.

## Example dashboard

![Mars storm predictor dashboard](storm_predictor.png)

## Real data
Download the total aerosol file from Michael Smith, "Perseverance MEDA/TIRS dust and
water ice retrievals", https://data.mendeley.com/datasets/jb26sh4j57/1 (CC BY 4.0), then:

    python convert_tirs.py <downloaded file>

Its optical depth is total aerosol (dust plus water ice clouds).
