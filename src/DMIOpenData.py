import os
import json
from datetime import datetime
import src.DMIOpenDataUtil as DMIOpenDataUtil


def main(var):
    
    if not os.path.exists(f"data"):
        os.makedirs(f"data")
    if not os.path.exists(f"data/{var}"):
        os.makedirs(f"data/{var}")

    while True:
        try:
            downloadData(var)
            break
        except RuntimeError as e:
            print(f"Base exception at {datetime.strftime(datetime.now(), "%Y-%m-%d %H:%M")} : {e}")
            break
        except Exception as e:
            print(f"Error at {datetime.strftime(datetime.now(), "%Y-%m-%d %H:%M")} : {e}")
            continue


def downloadData(var):
    params = DMIOpenDataUtil.generateParameters(var)

    stations = DMIOpenDataUtil.getStations()
    for s in stations:
        if s in DMIOpenDataUtil.getFinishedStations(var):
            continue

        params["stationId"] = s
        startYear = 1953
        for i in range(datetime.now().year - startYear):
            params["datetime"] = f'{DMIOpenDataUtil.formatDate(startYear + i)}/{DMIOpenDataUtil.formatDate(startYear + i + 1)}'

            observations = DMIOpenDataUtil.getObservations(params)
            if not observations:
                continue
            elif len(observations["features"]) == 0:
                continue
            else:
                with open(f"data/{var}/DA_{s}_{startYear + i}_{var}.geojson", "w") as f:
                    json.dump(observations, f)
