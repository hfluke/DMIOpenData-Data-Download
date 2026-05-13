import os
import datetime
import numpy as np
import src.DMIOpenDataRequests as DMIOpenDataRequests


def generateParameters(var): 

    if var == "snow":
        return {
            "stationId": None,
            "parameterId": "snow_depth",
            "datetime": None,
            "timeResolution": "day",
            "limit": 1_000
        }
    
    elif var == "wind":
        return {
            "stationId": None,
            "parameterId": "mean_wind_speed",
            "datetime": None,
            "timeResolution": "hour",
            "limit": 10_000
        }
    
    else:
        raise RuntimeError


###


def getYear(date):
    return (
        datetime.strptime(date, "%Y-%m-%dT%H:%M:%SZ") if date != None else datetime.now()
    ).year


def formatDate(year):
    return f"{year}-01-01T00:00:00Z"


def getStations():
    if "data/denmark_stations.npy" in os.listdir():
        return np.load("data/denmark_stations.npy")
    
    else:
        stationResponse = DMIOpenDataRequests.getStations()

        stations = stationResponse.json()
        stationIds = np.array([s["properties"]["stationId"] for s in stations["features"]])
        stationIdsUnique = np.unique(stationIds)

        np.save("data/denmark_stations.npy", stationIdsUnique)

        return stationIdsUnique


def getFinishedStations(dir):
    return np.unique(np.array([s[3:8] for s in os.listdir(f"data/{dir}/")])) 


def getObservations(params):
    observations = DMIOpenDataRequests.getObservations(params)
    if observations.status_code == 200:
        return observations.json()
    else:
        return False
    


