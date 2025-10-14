import ee
import numpy as np
import requests
import pandas as pd
from typing import Dict, Optional, Any, Tuple
from dotenv import load_dotenv
import os
import time

load_dotenv()

project = os.getenv("Google_Console_Project")

# Initialize Google Earth Engine
try:
    ee.Initialize(project=project)
except Exception as e:
    raise Exception(f"Failed to initialize GEE: {str(e)}")

# NASA API endpoint
NASA_API_URL = "https://power.larc.nasa.gov/api/temporal"

# In-memory TTL cache for API and GEE results
# Stores: key -> (expires_at_epoch_seconds, value)
_cache: Dict[str, Tuple[float, Any]] = {}

# Cache TTLs (seconds) per data kind
_CACHE_TTLS: Dict[str, int] = {
    # NASA daily and climatology can be cached for a day
    "rainfall": 24 * 60 * 60,
    "wind_speed": 24 * 60 * 60,
    "solar": 24 * 60 * 60,
    # GEE layers change slowly; cache longer
    "soil_texture": 2 * 24 * 60 * 60,
    "slope": 2 * 24 * 60 * 60,
    "ndvi": 2 * 24 * 60 * 60,
}

# Simple cache stats for observability (can be surfaced later)
CACHE_STATS: Dict[str, Dict[str, int]] = {
    "rainfall": {"hits": 0, "misses": 0},
    "wind_speed": {"hits": 0, "misses": 0},
    "solar": {"hits": 0, "misses": 0},
    "soil_texture": {"hits": 0, "misses": 0},
    "slope": {"hits": 0, "misses": 0},
    "ndvi": {"hits": 0, "misses": 0},
}

def _cache_get(key: str, kind: str):
    entry = _cache.get(key)
    if not entry:
        CACHE_STATS[kind]["misses"] += 1
        return None
    expires_at, value = entry
    if expires_at < time.time():
        # expired
        _cache.pop(key, None)
        CACHE_STATS[kind]["misses"] += 1
        return None
    CACHE_STATS[kind]["hits"] += 1
    return value

def _cache_set(key: str, value: Any, kind: str):
    ttl = _CACHE_TTLS.get(kind, 24 * 60 * 60)
    _cache[key] = (time.time() + ttl, value)

def _generate_cache_key(lat: float, lon: float, data_type: str) -> str:
    """Generate a unique cache key based on coordinates and data type."""
    return f"{lat}_{lon}_{data_type}"

def get_nasa_rainfall_data(lat: float, lon: float) -> float:
    """Fetch average annual rainfall from NASA API (1981-2024)."""
    cache_key = _generate_cache_key(lat, lon, "rainfall")
    cached = _cache_get(cache_key, "rainfall")
    if cached is not None:
        return cached

    params = {
        "parameters": "PRECTOTCORR",
        "community": "RE",
        "longitude": lon,
        "latitude": lat,
        "start": "19810101",
        "end": "20241231",
        "format": "JSON"
    }
    try:
        response = requests.get(f"{NASA_API_URL}/daily/point", params=params)
        response.raise_for_status()
        data = response.json()
        rainfall_values = list(data['properties']['parameter']['PRECTOTCORR'].values())
        rainfall_values = [val for val in rainfall_values if val >= 0]
        if not rainfall_values:
            _cache_set(cache_key, 0.0, "rainfall")
            return 0.0
        total_rainfall = np.sum(rainfall_values)
        avg_rainfall = total_rainfall / (2024 - 1981 + 1)
        result = min(avg_rainfall / 1000, 1.0)
        _cache_set(cache_key, result, "rainfall")
        return result
    except Exception:
        _cache_set(cache_key, 0.0, "rainfall")
        return 0.0

def get_nasa_wind_speed_data(lat: float, lon: float) -> float:
    """Fetch average wind speed from NASA API climatology."""
    cache_key = _generate_cache_key(lat, lon, "wind_speed")
    cached = _cache_get(cache_key, "wind_speed")
    if cached is not None:
        return cached

    params = {
        "parameters": "WS50M",
        "community": "RE",
        "longitude": lon,
        "latitude": lat,
        "format": "JSON"
    }
    try:
        response = requests.get(f"{NASA_API_URL}/climatology/point", params=params)
        response.raise_for_status()
        data = response.json()
        values = list(data['properties']['parameter']['WS50M'].values())
        values = [v for v in values if v >= 0]
        avg_speed = np.mean(values)
        if avg_speed < 3:
            result = 0.0
        elif avg_speed < 5:
            result = 0.2  
        elif avg_speed < 7:
            result = 0.5  
        elif avg_speed < 9:
            result = 0.75  
        elif avg_speed <= 12:
            result = 1.0  
        else:
            result = 0.0  

        _cache_set(cache_key, result, "wind_speed")
        return result
    except Exception:
        _cache_set(cache_key, 0.0, "wind_speed")
        return 0.0

def get_nasa_solar_data(lat: float, lon: float) -> Optional[pd.DataFrame]:
    """Fetch solar radiation and temperature data from NASA API."""
    cache_key = _generate_cache_key(lat, lon, "solar")
    cached = _cache_get(cache_key, "solar")
    if cached is not None:
        return cached

    params = {
        "parameters": "ALLSKY_SFC_SW_DWN,CLRSKY_SFC_SW_DWN,T2M",
        "community": "RE",
        "longitude": lon,
        "latitude": lat,
        "start": "19810101",
        "end": "20241231",
        "format": "JSON"
    }
    try:
        response = requests.get(f"{NASA_API_URL}/daily/point", params=params)
        response.raise_for_status()
        data = response.json()
        properties = data['properties']['parameter']
        dates = list(properties['ALLSKY_SFC_SW_DWN'].keys())
        df = pd.DataFrame({"Date": dates})
        df['ALLSKY_SFC_SW_DWN'] = df['Date'].map(properties['ALLSKY_SFC_SW_DWN'])
        df['CLRSKY_SFC_SW_DWN'] = df['Date'].map(properties['CLRSKY_SFC_SW_DWN'])
        df['T2M'] = df['Date'].map(properties['T2M'])
        df['Date'] = pd.to_datetime(df['Date'], format='%Y%m%d')
        df['Year'] = df['Date'].dt.year
        df['Month'] = df['Date'].dt.month
        df['DayOfYear'] = df['Date'].dt.dayofyear
        df = df[df['ALLSKY_SFC_SW_DWN'] > 0]
        df['Day_Sin'] = np.sin(2 * np.pi * df['DayOfYear'] / 365)
        df['Day_Cos'] = np.cos(2 * np.pi * df['DayOfYear'] / 365)
        df = df.sort_values('Date')
        df['SWDWN_7d_avg'] = df['ALLSKY_SFC_SW_DWN'].rolling(window=7, min_periods=1).mean()
        df['SWDWN_30d_avg'] = df['ALLSKY_SFC_SW_DWN'].rolling(window=30, min_periods=1).mean()
        df['T2M_7d_avg'] = df['T2M'].rolling(window=7, min_periods=1).mean()
        _cache_set(cache_key, df, "solar")
        return df
    except Exception:
        _cache_set(cache_key, None, "solar")
        return None

def get_soil_texture(lat: float, lon: float) -> float:
    """Fetch soil texture class from GEE."""
    cache_key = _generate_cache_key(lat, lon, "soil_texture")
    cached = _cache_get(cache_key, "soil_texture")
    if cached is not None:
        return cached

    try:
        soil_value = ee.Image("OpenLandMap/SOL/SOL_TEXTURE-CLASS_USDA-TT_M/v02") \
            .select('b0') \
            .reduceRegion(
                reducer=ee.Reducer.mean(),
                geometry=ee.Geometry.Point([lon, lat]),
                scale=30
            ).get('b0').getInfo()
        result = 0.0 if soil_value is None or soil_value < 0 else min(soil_value / 12, 1.0)
        _cache_set(cache_key, result, "soil_texture")
        return result
    except Exception:
        _cache_set(cache_key, 0.0, "soil_texture")
        return 0.0

def get_slope(lat: float, lon: float) -> float:
    """Fetch slope from GEE SRTM dataset."""
    cache_key = _generate_cache_key(lat, lon, "slope")
    cached = _cache_get(cache_key, "slope")
    if cached is not None:
        return cached

    try:
        slope_value = ee.Terrain.slope(ee.Image("USGS/SRTMGL1_003")) \
            .reduceRegion(
                reducer=ee.Reducer.mean(),
                geometry=ee.Geometry.Point([lon, lat]),
                scale=30
            ).get('slope').getInfo()
        result = 0.0 if slope_value is None or slope_value < 0 else min(slope_value / 45, 1.0)
        _cache_set(cache_key, result, "slope")
        return result
    except Exception:
        _cache_set(cache_key, 0.0, "slope")
        return 0.0

def get_ndvi_data(lat: float, lon: float, radius: float = 2000) -> Optional[Dict[str, float]]:
    """Fetch NDVI-based land cover data from GEE Sentinel-2."""
    cache_key = _generate_cache_key(lat, lon, f"ndvi_{radius}")
    cached = _cache_get(cache_key, "ndvi")
    if cached is not None:
        return cached

    try:
        point = ee.Geometry.Point([lon, lat])
        region = point.buffer(radius)
        s2 = ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED") \
            .filterBounds(region) \
            .filterDate('2020-01-01', '2023-12-31') \
            .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 5)) \
            .select(['B8', 'B4']) \
            .median()
        ndvi = s2.normalizedDifference(['B8', 'B4']).rename('NDVI')
        green_zone = ndvi.gt(0.4)
        barren_zone = ndvi.lt(0.2)
        green_buffer = green_zone.focal_max(radius=500, units='meters')
        afforestation_area = barren_zone.And(green_buffer)
        green = green_zone.reduceRegion(
            reducer=ee.Reducer.mean(), geometry=region, scale=30, maxPixels=1e9
        ).get('NDVI').getInfo()
        barren = barren_zone.reduceRegion(
            reducer=ee.Reducer.mean(), geometry=region, scale=30, maxPixels=1e9
        ).get('NDVI').getInfo()
        potential = afforestation_area.reduceRegion(
            reducer=ee.Reducer.mean(), geometry=region, scale=30, maxPixels=1e9
        ).get('NDVI').getInfo()
        result = {
            "green_cover": green if green is not None else 0.0,
            "barren_cover": barren if barren is not None else 0.0,
            "afforestation_potential": potential if potential is not None else 0.0
        }
        _cache_set(cache_key, result, "ndvi")
        return result
    except Exception:
        _cache_set(cache_key, None, "ndvi")
        return None
