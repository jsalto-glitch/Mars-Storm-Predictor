# Mars Storm Predictor

    pip install -r requirements.txt
    python main.py                      # runs on sample_data.csv
    python main.py mars_data.csv --threshold 0.9 --horizon 7
    pytest

Alternatively, open `main.ipynb` in VS Code and choose **Run All**. The generated
dashboard is displayed inline in the notebook and saved as `storm_predictor.png`.



## dashboard

![Mars storm predictor dashboard](storm_predictor.png)

## Real data
Download the total aerosol file from Michael Smith, "Perseverance MEDA/TIRS dust and
water ice retrievals", https://data.mendeley.com/datasets/jb26sh4j57/1 (CC BY 4.0), then:

    python convert_tirs.py <downloaded file>

Its optical depth is total aerosol (dust plus water ice clouds).

## Watch video for live demo
https://youtu.be/alo3kbGOSA8
