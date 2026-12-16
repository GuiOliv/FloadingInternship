from os import getenv
from pandas import DataFrame
from requests import get
from datetime import datetime, timedelta
from math import ceil

DIESEL_KGCO2LITRE = float(getenv("DIESEL_KGCO2LITRE"))
DIESEL_KWHLITRE = float(getenv("DIESEL_KWHLITRE"))
GRID_API_URL = "https://grid.deknijf.com/v1"

DIESEL_KGCO2KM = float(getenv("DIESEL_KGCO2KM"))
DIESEL_KGCO2KWH = float(getenv("DIESEL_KGCO2KWH"))
ETRUCK_KWHKM = float(getenv("ETRUCK_KWHKM"))


def kwh_to_kgCO2e_truck(kWh : float) -> float:
    return kWh * DIESEL_KGCO2KM

def kgCO2e_per_kwh_grid(start : datetime, end : datetime) -> dict:
    diff : timedelta = end - start
    if diff > timedelta(days=31):
        dict_info = {}
        iter : int = ceil(diff.days / 31)+2
        for i in range(iter):
            if i != 0:
                start = start + timedelta(days=31)
            end = start + timedelta(days=31)
            dict_info.update(kgCO2e_per_kwh_grid(start, end))

        return dict_info

        
    r = get(f'{GRID_API_URL}/intensity?country=NL&start={start.replace(microsecond=0).replace(tzinfo=None).isoformat()}&end={end.replace(microsecond=0).replace(tzinfo=None).isoformat()}')
    dict_info = {}
    json = r.json()

    while len(json['data']) == 0:
        if len(json['data']) > 0:
            break
        start = start + timedelta(days=1)
        end = end + timedelta(days=1)
        r = get(f'{GRID_API_URL}/intensity?country=NL&start={start.replace(microsecond=0).replace(tzinfo=None).isoformat()}&end={end.replace(microsecond=0).replace(tzinfo=None).isoformat()}')
        json = r.json()

    for d in json['data']:
        dict_info[d['timestamp']] = d['intensity'] / 1000

    return dict_info

def kgCO2e_session(start : datetime, end : datetime, totalenergy : float) -> float:
    segments = []
    duration = end - start

    if duration is None or end < start:
        return None 
    
    energy_per_hour = totalenergy / (duration.seconds / 3600)
    if int(duration.seconds / 60 / 60) > 0:
        next_hour_start = start + timedelta(hours=1)
        next_hour_start = next_hour_start.replace(minute=0, second=0, microsecond=0)
        if start.minute != 0:
            start_diff = next_hour_start - start
            start_prop = start_diff.seconds / 60 / 60
            segments.append(energy_per_hour * start_prop)

        for h in range(int((end.replace(minute=0, second=0, microsecond=0) - next_hour_start).seconds / 3600)):
            segments.append(energy_per_hour)

        if end.minute != 0:
            end_prop = end.minute / 60
            segments.append(energy_per_hour * end_prop)
    else:
        segments.append(energy_per_hour * duration.seconds * (1/3600))

    dict_intensities = kgCO2e_per_kwh_grid(start.replace(minute=0, second=0, microsecond=0), end)
    intensities = list(dict_intensities.values())

    total_kgCO2e = 0
    for i ,s in enumerate(segments):
        intensity = intensities[i]
        total_kgCO2e += intensity * s

    return total_kgCO2e

def savings(intensity):
    ev_emissions = ETRUCK_KWHKM * (intensity / 100)

    net_savings = DIESEL_KGCO2KM - ev_emissions
    return net_savings * (ETRUCK_KWHKM / 100)

def kgCO2e_session_with_savings(start : datetime, end : datetime, totalenergy : float, gridenergy:float) -> float:
    segments = []
    duration = end - start

    if duration is None or end < start:
        return None 
    
    energy_per_hour = (totalenergy if gridenergy < 0 else gridenergy) / (duration.seconds / 3600)
    if int(duration.seconds / 60 / 60) > 0:
        next_hour_start = start + timedelta(hours=1)
        next_hour_start = next_hour_start.replace(minute=0, second=0, microsecond=0)
        if start.minute != 0:
            start_diff = next_hour_start - start
            start_prop = start_diff.seconds / 60 / 60
            segments.append(energy_per_hour * start_prop)

        for h in range(int((end.replace(minute=0, second=0, microsecond=0) - next_hour_start).seconds / 3600)):
            segments.append(energy_per_hour)

        if end.minute != 0:
            end_prop = end.minute / 60
            segments.append(energy_per_hour * end_prop)
    else:
        segments.append(energy_per_hour * duration.seconds * (1/3600))

    dict_intensities = kgCO2e_per_kwh_grid(start.replace(minute=0, second=0, microsecond=0), end)
    intensities = list(dict_intensities.values())

    co2Saved = 0
    if gridenergy > 0:
        for i ,s in enumerate(segments):
            if len(intensities) - 1 > i:
                intensity = savings(intensities[i])
            else:
                intensity = sum(intensities) / len(intensities)

            co2Saved += intensity * s
    else:
        return totalenergy * DIESEL_KGCO2KWH

    return co2Saved 

def solar_co2_savings(kwh : float, emissionFactor : float) -> float:
    return kwh * emissionFactor
