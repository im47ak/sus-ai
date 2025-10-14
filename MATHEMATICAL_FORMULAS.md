# 📐 Mathematical Formulas Documentation - Social-Sus Platform

## 🎯 Overview
This document contains all mathematical formulas, equations, and algorithms used in the Social-Sus Sustainability Analysis Platform across the four main metrics: Solar Potential, Afforestation Feasibility, Water Harvesting, and Windmill Feasibility.

---

## 🌞 1. SOLAR POTENTIAL ANALYSIS

### 1.1 Data Source & Features
- **Source**: NASA Power API (1981-2024, daily data)
- **Primary Features**: ALLSKY_SFC_SW_DWN, CLRSKY_SFC_SW_DWN, T2M

### 1.2 Feature Engineering Formulas

#### 1.2.1 Seasonal Encoding
```
Day_Sin = sin(2π × DayOfYear / 365)
Day_Cos = cos(2π × DayOfYear / 365)
```
**Purpose**: Capture seasonal patterns mathematically

#### 1.2.2 Moving Averages
```
SWDWN_7d_avg = (1/7) × Σ(i=0 to 6) ALLSKY_SFC_SW_DWN[t-i]
SWDWN_30d_avg = (1/30) × Σ(i=0 to 29) ALLSKY_SFC_SW_DWN[t-i]  
T2M_7d_avg = (1/7) × Σ(i=0 to 6) T2M[t-i]
```
**Purpose**: Smooth out short-term fluctuations, capture trends

#### 1.2.3 CatBoost Prediction Model
```
Feature Vector: X = [Year, Month, DayOfYear, CLRSKY_SFC_SW_DWN, T2M, Day_Sin, Day_Cos, SWDWN_7d_avg, SWDWN_30d_avg, T2M_7d_avg]
Target: y = ALLSKY_SFC_SW_DWN

CatBoost Parameters:
- iterations = 1500
- learning_rate = 0.03  
- depth = 8
- loss_function = RMSE
```

#### 1.2.4 Solar Feasibility Classification
```
if yearly_average > 5.0:
    result = "Excellent potential"
elif 3.5 ≤ yearly_average ≤ 5.0:
    result = "Good potential" 
elif 2.0 ≤ yearly_average < 3.5:
    result = "Moderate potential"
else:
    result = "Low potential"
```

---

## 🌳 2. AFFORESTATION FEASIBILITY ANALYSIS

### 2.1 Data Source
- **Source**: Google Earth Engine - Sentinel-2 Satellite Imagery
- **Dataset**: COPERNICUS/S2_SR_HARMONIZED (2020-2023)
- **Bands Used**: B8 (NIR), B4 (Red)

### 2.2 NDVI Calculation
```
NDVI = (B8 - B4) / (B8 + B4)

Where:
- B8 = Near-Infrared band (vegetation reflection)
- B4 = Red band (vegetation absorption)
- Range: [-1, 1], where higher values indicate more vegetation
```

### 2.3 Land Cover Classification
```
Green Zone: NDVI > 0.4 (Dense vegetation)
Barren Zone: NDVI < 0.2 (Sparse/no vegetation)  
Afforestation Potential = Barren Zone ∩ Green Buffer Zone

Where Green Buffer = Green Zone expanded by 500m radius
```

### 2.4 Area Calculations
```
Green Cover % = (Green Pixels / Total Pixels) × 100
Barren Land % = (Barren Pixels / Total Pixels) × 100  
Afforestation Potential % = (Potential Pixels / Total Pixels) × 100
```

### 2.5 Feasibility Logic
```
if (Green Cover > 20%) AND (Afforestation Potential > 10%):
    feasibility = "Feasible"
else:
    feasibility = "Not Feasible"
```

---

## 💧 3. WATER HARVESTING SCORE CALCULATION

### 3.1 Individual Component Calculations

#### 3.1.1 Rainfall Score
```
Source: NASA Power API (PRECTOTCORR, 1981-2024)

Total Rainfall = Σ(all daily rainfall values > 0)
Average Annual Rainfall = Total Rainfall / (2024 - 1981 + 1)
Rainfall Score = min(Average Annual Rainfall / 1000, 1.0)
```
**⚠️ FORMULA ISSUE**: The division by 1000 seems arbitrary. Should be normalized based on regional rainfall patterns.

#### 3.1.2 Soil Texture Score  
```
Source: OpenLandMap/SOL/SOL_TEXTURE-CLASS_USDA-TT_M/v02

✅ CORRECTED: Soil Score = min(soil_value / 12, 1.0)
```
**Note**: You correctly fixed this from `/100` to `/12` (USDA soil texture classes range 1-12)

#### 3.1.3 Slope Score
```
Source: USGS/SRTMGL1_003 SRTM elevation data

Raw Slope = SRTM terrain slope (in degrees)
Slope Score = min(slope_value / 45, 1.0)

For Water Harvesting: Slope Score = 1.0 - Slope Score  
(Lower slope is better for water collection)
```

### 3.2 Final Water Harvesting Score
```
🔴 CURRENT (INCORRECT):
Final Score = (0.5 × Rainfall) + (0.3 × Soil) + (0.2 × Slope)

❌ BUG FOUND: The current code doesn't invert slope score!
Should be:
Final Score = (0.5 × Rainfall) + (0.3 × Soil) + (0.2 × (1.0 - Slope))
```

### 3.3 Feasibility Thresholds
```
if Final Score ≥ 0.6: "Feasible"
elif Final Score ≥ 0.4: "Moderately Feasible"  
else: "Not Feasible"
```

---

## 💨 4. WINDMILL FEASIBILITY ANALYSIS

### 4.1 Wind Speed Score
```
Source: NASA Power API (WS50M - Wind Speed at 50m)

Piecewise Linear Function:
if wind_speed < 3: score = 0.0
elif wind_speed < 5: score = 0.2
elif wind_speed < 7: score = 0.5  
elif wind_speed < 9: score = 0.75
elif wind_speed ≤ 12: score = 1.0
else: score = 0.0  (too high, dangerous)
```

### 4.2 Slope Score  
```
🔴 CRITICAL BUG FOUND:
Current Code: slope_score = max(1.0 - ((get_slope(lat, lon)*45) / 15.0), 0.0)

❌ WRONG: This multiplies by 45 (converting back to degrees) then divides by 15
✅ SHOULD BE: slope_score = max(1.0 - (get_slope(lat, lon) / 15.0), 0.0)

Because get_slope() already returns normalized value [0,1], not raw degrees!
```

### 4.3 Land Score
```
Source: NDVI barren land calculation
Land Score = Barren Cover Percentage
(Higher barren land = better for windmill installation)
```

### 4.4 Final Windmill Score
```
Final Score = (0.5 × Wind Score) + (0.3 × Slope Score) + (0.2 × Land Score)
```

---

## 🚨 CRITICAL ISSUES FOUND

### 1. **Water Harvesting Slope Bug** ❌
**File**: `gee_water.py`
**Issue**: Not inverting slope score for water harvesting
**Current**: `final_score = (0.5 * rainfall_score) + (0.3 * soil_score) + (0.2 * slope_score)`
**Should be**: `final_score = (0.5 * rainfall_score) + (0.3 * soil_score) + (0.2 * (1.0-slope_score))`

### 2. **Windmill Slope Calculation Bug** ❌
**File**: `windmill.py`  
**Issue**: Double multiplication by 45 degrees
**Current**: `slope_score=max(1.0 - ((get_slope(lat, lon)*45) / 15.0), 0.0)`
**Should be**: `slope_score=max(1.0 - (get_slope(lat, lon)*45 / 15.0), 0.0)` OR `slope_score=max(1.0 - (raw_slope_degrees / 15.0), 0.0)`

### 3. **Rainfall Normalization Question** ⚠️
**File**: `data_loader.py`
**Issue**: Division by 1000 may not be scientifically justified
**Current**: `result = min(avg_rainfall / 1000, 1.0)`
**Consider**: Regional normalization or percentile-based scoring

---

## 🔧 RECOMMENDED FIXES

### Priority 1: Fix Critical Bugs
1. Fix water harvesting slope inversion
2. Fix windmill slope calculation  
3. Verify rainfall normalization

### Priority 2: Enhancement Opportunities
1. Add confidence intervals to predictions
2. Implement regional normalization factors
3. Add seasonal variation analysis
4. Include uncertainty quantification

---

## 📊 MATHEMATICAL COMPLEXITY ANALYSIS

### Time Complexity
- **Solar Prediction**: O(n log n) - CatBoost training
- **NDVI Processing**: O(m²) - Satellite image processing  
- **Water/Wind Scoring**: O(1) - Simple arithmetic
- **Overall System**: O(n log n + m²)

### Space Complexity  
- **Caching System**: O(k) where k = unique coordinate pairs
- **Satellite Data**: O(m²) for image tiles
- **Model Storage**: O(f × d) where f=features, d=depth

---

*Last Updated: September 27, 2025*
*Status: ⚠️ Critical bugs identified and documented*