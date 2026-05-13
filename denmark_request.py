import os
import requests
import numpy as np
from datetime import datetime


def getYear(date):
    return (
        datetime.strptime(date, "%Y-%m-%dT%H:%M:%SZ") if date != None else datetime.now()
    ).year


def formatDate(year):
    return f"{year}-01-01T00:00:00Z"


def getStations():
    
    if "denmark_stations.npy" in os.listdir():
        return np.load("denmark_stations.npy")
    
    else:
        station_response = requests.get(
            url="https://opendataapi.dmi.dk/v2/climateData/collections/station/items",
        )

        stations = station_response.json()
        stationIds = np.array([s["properties"]["stationId"] for s in stations["features"]])
        stationIdsUnique = np.unique(stationIds)

        np.save("denmark_stations.npy", stationIdsUnique)

        return stationIdsUnique
    

def getFinishedStations(dir):
    return np.unique(np.array([s[3:8] for s in os.listdir(f"data/{dir}/")])) 


def requestData(var):

    if var == "snow":
        value = "snow_depth"
        timeRes = "day"
        lim = 1_000
    elif var == "wind":
        # value = "mean_wind_speed"
        value = "max_wind_speed_10min"
        timeRes = "hour"
        lim = 10_000
    else:
        return False
    dir = "daily" if timeRes == "day" else "hourly"

    stations = getStations()
    for s in stations:

        if s in getFinishedStations(dir):
            continue

        # if not value in stationProps["parameterId"]:
        #     continue

        params = {
            "stationId": s,
            "parameterId": value,
            "datetime": None,
            "timeResolution": timeRes,
            "limit": lim
        }

        startYear = 1953 # getYear(stationProps["operationFrom"])
        endYear = 2026 # getYear(stationProps["operationTo"])

        for i in range(endYear - startYear + 1):

            params["datetime"] = f'{formatDate(startYear + i)}/{formatDate(startYear + i + 1)}'

            stationValue_response = requests.get(
                url="https://opendataapi.dmi.dk/v2/climateData/collections/stationValue/items",
                params=params
            )

            with open(f"data/{dir}/DA_{s}_{startYear + i}_{var}.geojson", "wb") as f:
                f.write(stationValue_response.content)


requestData("wind")



