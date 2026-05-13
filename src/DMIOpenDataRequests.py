import requests


def getStations():
    return requests.get(
        url="https://opendataapi.dmi.dk/v2/climateData/collections/station/items",
    )


def getObservations(params):
    return requests.get(
        url="https://opendataapi.dmi.dk/v2/climateData/collections/stationValue/items",
        params=params
    )
