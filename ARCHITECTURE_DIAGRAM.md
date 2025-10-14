# 🏗️ Social-Sus Platform - Complete Architecture Diagram

## 🎯 High-Level System Overview

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          SUSTAINABILITY ANALYSIS PLATFORM                       │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────┐    HTTP/JSON     ┌─────────────────┐                     │
│  │   FRONTEND      │ ◄──────────────► │    BACKEND      │                     │
│  │   React.js      │                  │   Python/FastAPI│                     │
│  │   Port 3000     │                  │   Port 8000     │                     │
│  └─────────────────┘                  └─────────────────┘                     │
│                                                 │                               │
│                                                 ▼                               │
│                                    ┌─────────────────┐                         │
│                                    │ EXTERNAL APIs   │                         │
│                                    │ • NASA Power    │                         │
│                                    │ • Google AI     │                         │
│                                    │ • Google EE     │                         │
│                                    └─────────────────┘                         │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 🎨 Frontend Architecture (React.js)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                               FRONTEND LAYER                                   │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────┐                                                           │
│  │    App.jsx      │  ◄─── Main Router Component                               │
│  │                 │       • Routes management                                 │
│  │   BrowserRouter │       • Path: / → Map.jsx                                │
│  │                 │       • Path: /result → Result.jsx                       │
│  └─────────────────┘                                                           │
│           │                                                                     │
│           ▼                                                                     │
│  ┌─────────────────┐                                                           │
│  │    Map.jsx      │  ◄─── Landing & Interaction Page                         │
│  │                 │       • Interactive Leaflet map                          │
│  │ ┌─────────────┐ │       • Global location search (Nominatim API)          │
│  │ │   Leaflet   │ │       • Coordinate input forms                           │
│  │ │    Map      │ │       • Submit coordinates to backend                    │
│  │ │ Component   │ │       • Loading states & error handling                  │
│  │ └─────────────┘ │       • Cosmic theme with animations                     │
│  └─────────────────┘                                                           │
│           │                                                                     │
│           │ POST /sustainability-result                                        │
│           ▼                                                                     │
│  ┌─────────────────┐                                                           │
│  │   Result.jsx    │  ◄─── Results Dashboard                                  │
│  │                 │       • Display analysis results                         │
│  │ ┌─────────────┐ │       • 4 sustainability metric cards                    │
│  │ │Static Leaflet│ │       • AI recommendations parsing                       │
│  │ │    Map      │ │       • Color-coded feasibility indicators              │
│  │ │  Component  │ │       • Location name resolution (reverse geocoding)     │
│  │ └─────────────┘ │       • Responsive grid layout                           │
│  └─────────────────┘                                                           │
│                                                                                 │
│  Supporting Files:                                                              │
│  • index.js ◄─── React app initialization                                      │
│  • style.css ◄─── Cosmic theme, animations, responsive design                  │
│  • tailwind.config.js ◄─── Tailwind CSS configuration                         │
│  • package.json ◄─── Dependencies (React, Leaflet, Axios, etc.)               │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 🐍 Backend Architecture (Python/FastAPI)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                               BACKEND LAYER                                    │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────┐  ◄─── MAIN API GATEWAY                                   │
│  │    app.py       │                                                           │
│  │                 │  📍 Main Endpoints:                                       │
│  │ FastAPI App     │    • POST /sustainability-result                         │
│  │ CORS Middleware │    • GET /health                                          │
│  │ Pydantic Models │                                                           │
│  │ Error Handling  │  🔄 Request Flow:                                         │
│  │ Logging Setup   │    1. Receive coordinates                                │
│  └─────────────────┘    2. Call 4 analysis modules                           │
│           │              3. Get AI recommendations                             │
│           │              4. Return structured response                         │
│           ▼                                                                     │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────────┐│
│  │                        ANALYSIS MODULES LAYER                              ││
│  ├─────────────────────────────────────────────────────────────────────────────┤│
│  │                                                                             ││
│  │ ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐ ┌──────────────┐││
│  │ │solar_predictor.py│ │gee_afforestation│ │  gee_water.py   │ │ windmill.py  │││
│  │ │                 │ │     .py         │ │                 │ │              │││
│  │ │🌞 SOLAR ANALYSIS│ │🌳 TREE ANALYSIS │ │💧 WATER ANALYSIS│ │💨 WIND ANALYS│││
│  │ │                 │ │                 │ │                 │ │              │││
│  │ │• ML Pipeline    │ │• Satellite Data │ │• Multi-factor   │ │• Multi-factor│││
│  │ │• CatBoost Model │ │• NDVI Calculation│ │  Scoring        │ │  Scoring     │││
│  │ │• Feature Eng.   │ │• Land Cover     │ │• Weighted Algo  │ │• Optimal     │││
│  │ │• 40yr NASA Data │ │• Spatial Analysis│ │• Thresholds     │ │  Conditions  │││
│  │ │• Real-time Pred │ │• Feasibility    │ │• Feasibility    │ │• Feasibility │││
│  │ └─────────────────┘ └─────────────────┘ └─────────────────┘ └──────────────┘││
│  │           │                   │                   │                │       ││
│  │           └───────────────────┼───────────────────┼────────────────┘       ││
│  │                               ▼                   ▼                        ││
│  └─────────────────────────────────────────────────────────────────────────────┘│
│                                                                                 │
│  ┌─────────────────┐  ◄─── DATA ACCESS LAYER                                  │
│  │ data_loader.py  │                                                           │
│  │                 │  📡 External API Integrations:                            │
│  │ 🗄️ DATA HUB     │                                                           │
│  │                 │  NASA Power API Functions:                                │
│  │ • Caching System│    • get_nasa_solar_data() → 40yr solar/temp data        │
│  │ • Error Handling│    • get_nasa_rainfall_data() → 40yr precipitation       │
│  │ • API Wrappers  │    • get_nasa_wind_speed_data() → climatology wind       │
│  │ • Data Processing│                                                          │
│  │ • Feature Eng.  │  Google Earth Engine Functions:                          │
│  └─────────────────┘    • get_soil_texture() → soil composition               │
│           │              • get_slope() → SRTM elevation data                   │
│           │              • get_ndvi_data() → Sentinel-2 satellite imagery     │
│           ▼                                                                     │
│                                                                                 │
│  ┌─────────────────┐  ◄─── AI ENHANCEMENT LAYER                               │
│  │    ai.py        │                                                           │
│  │                 │  🤖 Google Gemini Integration:                            │
│  │ 🧠 AI PROCESSOR │    • Structured prompt engineering                        │
│  │                 │    • Technical data → Human recommendations               │
│  │ • Gemini 2.0    │    • Context-aware analysis                              │
│  │ • Prompt Eng.   │    • Formatted output for frontend                       │
│  │ • Data Analysis │    • Error handling & fallbacks                          │
│  └─────────────────┘                                                           │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 🌐 External APIs Integration Layer

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                           EXTERNAL APIS LAYER                                  │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────┐                                                           │
│  │   NASA POWER    │  🛰️ Climate Data Authority                               │
│  │      API        │                                                           │
│  │                 │  📊 Data Provided:                                        │
│  │ 🌍 Global       │    • ALLSKY_SFC_SW_DWN → Solar radiation (all sky)       │
│  │ 🕐 1981-2024    │    • CLRSKY_SFC_SW_DWN → Solar radiation (clear sky)     │
│  │ 📅 Daily Data   │    • T2M → Temperature at 2 meters                       │
│  │ ⚡ Free Tier    │    • PRECTOTCORR → Precipitation corrected               │
│  │                 │    • WS50M → Wind speed at 50 meters                     │
│  └─────────────────┘                                                           │
│           │                                                                     │
│           │ HTTPS REST API                                                     │
│           ▼                                                                     │
│                                                                                 │
│  ┌─────────────────┐                                                           │
│  │ GOOGLE EARTH    │  🛰️ Satellite Data Platform                              │
│  │    ENGINE       │                                                           │
│  │                 │  🗺️ Datasets Used:                                        │
│  │ 🌍 Global       │    • COPERNICUS/S2_SR_HARMONIZED → Sentinel-2 imagery    │
│  │ 🛰️ Multi-sensor │    • USGS/SRTMGL1_003 → SRTM elevation data             │
│  │ 📡 Real-time    │    • OpenLandMap/SOL/SOL_TEXTURE → Soil classification   │
│  │ 🔑 Auth Required│                                                           │
│  │                 │  📐 Analysis Performed:                                   │
│  └─────────────────┘    • NDVI calculation → Vegetation index                 │
│           │              • Terrain slope → Gradient analysis                   │
│           │              • Spatial operations → Buffering, masking            │
│           │                                                                     │
│           │ Python API Client                                                  │
│           ▼                                                                     │
│                                                                                 │
│  ┌─────────────────┐                                                           │
│  │  GOOGLE GEMINI  │  🤖 AI Language Model                                     │
│  │      API        │                                                           │
│  │                 │  💡 AI Capabilities:                                      │
│  │ 🧠 Gemini 2.0   │    • Technical data interpretation                        │
│  │ 📝 Text Gen     │    • Contextual recommendations                           │
│  │ 🔑 API Key      │    • Structured output formatting                         │
│  │ ⚡ Fast Response│    • Domain-specific knowledge                            │
│  │                 │    • Error handling & graceful degradation               │
│  └─────────────────┘                                                           │
│                                                                                 │
│  ┌─────────────────┐                                                           │
│  │ OPENSTREETMAP   │  🗺️ Geocoding Services (Frontend)                        │
│  │   NOMINATIM     │                                                           │
│  │                 │  🔍 Services Provided:                                    │
│  │ 🌍 Global       │    • Forward geocoding → Place name to coordinates       │
│  │ 🆓 Free         │    • Reverse geocoding → Coordinates to place name       │
│  │ 🔍 Search       │    • Auto-complete suggestions                            │
│  │ 📍 Locations    │    • Address parsing and formatting                      │
│  │                 │    • Multi-language support                              │
│  └─────────────────┘                                                           │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 🔄 Complete Data Flow Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                            COMPLETE DATA FLOW                                  │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│ 👤 USER INTERACTION                                                             │
│ ┌─────────────────┐                                                             │
│ │ 1. User clicks  │                                                             │
│ │    on map or    │ ────┐                                                       │
│ │    searches     │     │                                                       │
│ │    location     │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ 2. Coordinates  │                                                             │
│ │    captured     │ ────┐                                                       │
│ │    (lat, lng)   │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ 3. POST request │                                                             │
│ │    to backend   │ ────┐                                                       │
│ │    /sustain...  │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│                                                                                 │
│ 🔀 PARALLEL PROCESSING (All happen simultaneously)                             │
│                                                                                 │
│ ┌─────────────────┐   ┌─────────────────┐   ┌─────────────────┐                │
│ │ 🌞 SOLAR BRANCH │   │ 🌳 TREE BRANCH  │   │ 💧 WATER BRANCH │                │
│ └─────────────────┘   └─────────────────┘   └─────────────────┘                │
│          │                      │                      │                       │
│          ▼                      ▼                      ▼                       │
│ ┌─────────────────┐   ┌─────────────────┐   ┌─────────────────┐                │
│ │ NASA API Call   │   │ GEE Sentinel-2  │   │ NASA Rainfall   │                │
│ │ • Solar data    │   │ • NDVI analysis │   │ • 40yr precip   │                │
│ │ • Temperature   │   │ • Land cover    │   │ • Daily data    │                │
│ │ • 40 years      │   │ • Spatial ops   │   │ • Normalization │                │
│ └─────────────────┘   └─────────────────┘   └─────────────────┘                │
│          │                      │                      │                       │
│          ▼                      ▼                      ▼                       │
│ ┌─────────────────┐   ┌─────────────────┐   ┌─────────────────┐                │
│ │ ML Processing   │   │ Vegetation      │   │ GEE Soil Data   │                │
│ │ • Feature eng   │   │ Analysis        │   │ • Texture class │                │
│ │ • CatBoost      │   │ • Green zones   │   │ • Permeability  │                │
│ │ • Train & pred  │   │ • Barren zones  │   │ • Classification│                │
│ └─────────────────┘   └─────────────────┘   └─────────────────┘                │
│          │                      │                      │                       │
│          ▼                      ▼                      ▼                       │
│ ┌─────────────────┐   ┌─────────────────┐   ┌─────────────────┐                │
│ │ Solar Score     │   │ Afforestation   │   │ SRTM Elevation  │                │
│ │ • kWh/m²/day    │   │ Score           │   │ • Slope calc    │                │
│ │ • Feasibility   │   │ • Feasibility   │   │ • Gradient      │                │
│ │ • Category      │   │ • Percentages   │   │ • Normalization │                │
│ └─────────────────┘   └─────────────────┘   └─────────────────┘                │
│                                                      │                         │
│                                                      ▼                         │
│ ┌─────────────────┐                        ┌─────────────────┐                │
│ │ 💨 WIND BRANCH  │                        │ Water Score     │                │
│ └─────────────────┘                        │ • Weighted sum  │                │
│          │                                 │ • Feasibility   │                │
│          ▼                                 │ • Thresholds    │                │
│ ┌─────────────────┐                        └─────────────────┘                │
│ │ NASA Wind Data  │                                 │                         │
│ │ • Climatology   │                                 │                         │
│ │ • 50m height    │                                 │                         │
│ │ • Speed ranges  │                                 │                         │
│ └─────────────────┘                                 │                         │
│          │                                          │                         │
│          ▼                                          │                         │
│ ┌─────────────────┐                                 │                         │
│ │ Multi-factor    │                                 │                         │
│ │ Analysis        │                                 │                         │
│ │ • Wind score    │                                 │                         │
│ │ • Slope score   │                                 │                         │
│ │ • Land score    │                                 │                         │
│ └─────────────────┘                                 │                         │
│          │                                          │                         │
│          ▼                                          │                         │
│ ┌─────────────────┐                                 │                         │
│ │ Wind Score      │                                 │                         │
│ │ • Feasibility   │                                 │                         │
│ │ • Weighted calc │                                 │                         │
│ └─────────────────┘                                 │                         │
│          │                                          │                         │
│          └──────────────────┬───────────────────────┘                         │
│                             ▼                                                 │
│                                                                                 │
│ 🤖 AI ENHANCEMENT                                                               │
│ ┌─────────────────┐                                                             │
│ │ Combine Results │                                                             │
│ │ • All 4 scores  │ ────┐                                                       │
│ │ • Technical data│     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Gemini AI Call  │                                                             │
│ │ • Structured    │ ────┐                                                       │
│ │   prompt        │     │                                                       │
│ │ • Context aware │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ AI Recommend.   │                                                             │
│ │ • Human-readable│ ────┐                                                       │
│ │ • Actionable    │     │                                                       │
│ │ • Categorized   │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│                                                                                 │
│ 📤 RESPONSE ASSEMBLY                                                            │
│ ┌─────────────────┐                                                             │
│ │ JSON Response   │                                                             │
│ │ • Report data   │ ────┐                                                       │
│ │ • AI recommen.  │     │                                                       │
│ │ • Status codes  │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Frontend Render │                                                             │
│ │ • Dashboard     │                                                             │
│ │ • Charts        │                                                             │
│ │ • Recomm cards  │                                                             │
│ └─────────────────┘                                                             │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 🧠 Machine Learning Pipeline Detail (Solar Predictor)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         MACHINE LEARNING PIPELINE                              │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│ 📊 DATA ACQUISITION                                                             │
│ ┌─────────────────┐                                                             │
│ │ NASA Power API  │                                                             │
│ │ 40+ Years Data  │ ────┐                                                       │
│ │ Daily Records   │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Raw Data        │                                                             │
│ │ • ALLSKY_SFC_SW │ ────┐ Target Variable                                       │
│ │ • CLRSKY_SFC_SW │     │                                                       │
│ │ • T2M (Temp)    │     │                                                       │
│ │ • Dates         │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│                                                                                 │
│ 🔧 FEATURE ENGINEERING                                                          │
│ ┌─────────────────┐                                                             │
│ │ Time Features   │                                                             │
│ │ • Year          │ ────┐                                                       │
│ │ • Month         │     │                                                       │
│ │ • DayOfYear     │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Seasonal        │                                                             │
│ │ Patterns        │ ────┐                                                       │
│ │ • Day_Sin       │     │ Mathematical seasonal encoding                       │
│ │ • Day_Cos       │     │ sin(2π × day/365), cos(2π × day/365)                │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Moving Averages │                                                             │
│ │ • 7-day avg     │ ────┐                                                       │
│ │ • 30-day avg    │     │ Trend capture                                        │
│ │ • Temp 7-day    │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│                                                                                 │
│ 🎯 MODEL TRAINING                                                               │
│ ┌─────────────────┐                                                             │
│ │ Train/Test Split│                                                             │
│ │ • 80% Training  │ ────┐                                                       │
│ │ • 20% Testing   │     │                                                       │
│ │ • Random seed   │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ CatBoost Model  │                                                             │
│ │ • 1500 trees    │ ────┐                                                       │
│ │ • Depth 8       │     │ Hyperparameters                                      │
│ │ • LR 0.03       │     │                                                       │
│ │ • Early stop    │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│                                                                                 │
│ 🔮 PREDICTION                                                                   │
│ ┌─────────────────┐                                                             │
│ │ 2024 Data       │                                                             │
│ │ Filter          │ ────┐                                                       │
│ │ Current Year    │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Model.predict() │                                                             │
│ │ • Daily preds   │ ────┐                                                       │
│ │ • Vector output │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Yearly Average  │                                                             │
│ │ • Mean of preds │ ────┐                                                       │
│ │ • kWh/m²/day    │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│                                                                                 │
│ 📈 RESULT CLASSIFICATION                                                        │
│ ┌─────────────────┐                                                             │
│ │ Thresholds      │                                                             │
│ │ • >5.0: Excellent│ ────┐                                                      │
│ │ • 3.5-5: Good   │     │                                                       │
│ │ • 2-3.5: Moderate│     │                                                      │
│ │ • <2: Low       │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Final Output    │                                                             │
│ │ • Numeric score │                                                             │
│ │ • Text category │                                                             │
│ │ • Recommendation│                                                             │
│ └─────────────────┘                                                             │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 🛰️ Satellite Data Processing Pipeline (NDVI Analysis)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                      SATELLITE DATA PROCESSING                                 │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│ 🛰️ DATA ACQUISITION                                                            │
│ ┌─────────────────┐                                                             │
│ │ Sentinel-2      │                                                             │
│ │ Collection      │ ────┐                                                       │
│ │ 2020-2023       │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Spatial Filter  │                                                             │
│ │ • Point buffer  │ ────┐ 2km or 5km radius                                    │
│ │ • Region bounds │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Quality Filter  │                                                             │
│ │ • <5% clouds    │ ────┐                                                       │
│ │ • Clear imagery │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Band Selection  │                                                             │
│ │ • B8 (NIR)      │ ────┐ Near-Infrared & Red bands                            │
│ │ • B4 (Red)      │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Temporal        │                                                             │
│ │ Composite       │ ────┐ Median of all images                                 │
│ │ • Median values │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│                                                                                 │
│ 🔍 NDVI CALCULATION                                                             │
│ ┌─────────────────┐                                                             │
│ │ NDVI Formula    │                                                             │
│ │ (NIR - Red)     │ ────┐                                                       │
│ │ -----------     │     │ Normalized Difference Vegetation Index               │
│ │ (NIR + Red)     │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ NDVI Image      │                                                             │
│ │ • Range: -1 to 1│ ────┐                                                       │
│ │ • Per pixel     │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│                                                                                 │
│ 🏞️ LAND COVER CLASSIFICATION                                                   │
│ ┌─────────────────┐                                                             │
│ │ Green Zones     │                                                             │
│ │ • NDVI > 0.4    │ ────┐ Healthy vegetation                                   │
│ │ • Dense veget.  │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Barren Zones    │                                                             │
│ │ • NDVI < 0.2    │ ────┐ Bare soil, rock, urban                              │
│ │ • Sparse veget. │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│                                                                                 │
│ 🌱 SPATIAL ANALYSIS                                                             │
│ ┌─────────────────┐                                                             │
│ │ Green Buffer    │                                                             │
│ │ • 500m expand   │ ────┐ Areas near vegetation                                │
│ │ • Focal maximum │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Afforestation   │                                                             │
│ │ Potential       │ ────┐ Barren AND near green                               │
│ │ • Intersection  │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│                                                                                 │
│ 📊 STATISTICS CALCULATION                                                       │
│ ┌─────────────────┐                                                             │
│ │ Area Percentages│                                                             │
│ │ • Green cover % │ ────┐                                                       │
│ │ • Barren land % │     │ Mean values across region                            │
│ │ • Planting pot %│     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Final Metrics   │                                                             │
│ │ • 3 percentages │                                                             │
│ │ • Feasibility   │                                                             │
│ │ • Cached result │                                                             │
│ └─────────────────┘                                                             │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 💾 Caching & Performance Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        CACHING & PERFORMANCE LAYER                             │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│ 🔑 CACHE KEY GENERATION                                                         │
│ ┌─────────────────┐                                                             │
│ │ Key Format      │                                                             │
│ │ lat_lon_type    │ ────┐ Example: "12.34_56.78_rainfall"                      │
│ │ Unique per      │     │                                                       │
│ │ location+data   │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│                                                                                 │
│ 💾 IN-MEMORY CACHE                                                              │
│ ┌─────────────────┐                                                             │
│ │ Cache Dictionary│                                                             │
│ │ _cache = {}     │ ────┐                                                       │
│ │ Key-Value Store │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│                                                                                 │
│ 🎯 CACHE STRATEGY                                                               │
│ ┌─────────────────┐   ┌─────────────────┐   ┌─────────────────┐                │
│ │ NASA Data       │   │ GEE Data        │   │ AI Results      │                │
│ │ • 40yr datasets │   │ • Satellite img │   │ • Not cached    │                │
│ │ • Rarely change │   │ • Updated freq. │   │ • Dynamic gen   │                │
│ │ • Perfect cache │   │ • Good for cache│   │ • Always fresh  │                │
│ └─────────────────┘   └─────────────────┘   └─────────────────┘                │
│                                                                                 │
│ ⚡ PERFORMANCE BENEFITS                                                          │
│ ┌─────────────────────────────────────────────────────────────────────────────┐ │
│ │ 🚀 Speed Improvements:                                                      │ │
│ │   • First request: 2-3 minutes (full API calls)                           │ │
│ │   • Cached request: 5-10 seconds (no external calls)                      │ │
│ │   • ML training: Still required (location-specific)                       │ │
│ │                                                                            │ │
│ │ 💰 Cost Savings:                                                           │ │
│ │   • NASA API: Free but rate limited                                       │ │
│ │   • Google Earth Engine: Quota-based                                      │ │
│ │   • Gemini API: Per-request pricing                                       │ │
│ │                                                                            │ │
│ │ 🛡️ Reliability:                                                            │ │
│ │   • Reduces external API dependencies                                      │ │
│ │   • Handles temporary API failures                                         │ │
│ │   • Consistent response times                                              │ │
│ └─────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 🎨 Frontend UI Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                             FRONTEND UI LAYER                                  │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│ 🎨 COSMIC THEME DESIGN                                                          │
│ ┌─────────────────┐                                                             │
│ │ Color Palette   │                                                             │
│ │ • Background:   │ ────┐                                                       │
│ │   #0f0617       │     │ Deep space purple                                    │
│ │ • Primary:      │     │                                                       │
│ │   #7c3aed       │     │ Electric purple                                      │
│ │ • Accent:       │     │                                                       │
│ │   #a78bfa       │     │ Light purple                                         │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│                                                                                 │
│ ✨ VISUAL EFFECTS                                                               │
│ ┌─────────────────┐                                                             │
│ │ Fixed Background│                                                             │
│ │ • Gradient      │ ────┐                                                       │
│ │ • Animated stars│     │ Cosmic atmosphere                                    │
│ │ • Glow effects  │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Scroll Behavior │                                                             │
│ │ • Snap scrolling│ ────┐                                                       │
│ │ • Smooth trans. │     │ Professional feel                                    │
│ │ • Fixed elements│     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│                                                                                 │
│ 🗺️ MAP INTEGRATION                                                              │
│ ┌─────────────────┐                                                             │
│ │ Leaflet Library │                                                             │
│ │ • Interactive   │ ────┐                                                       │
│ │ • Click handler │     │ OpenStreetMap tiles                                  │
│ │ • Markers       │     │                                                       │
│ │ • Popups        │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Search Function │                                                             │
│ │ • Nominatim API │ ────┐                                                       │
│ │ • Autocomplete  │     │ Global location search                               │
│ │ • Debounced     │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│                                                                                 │
│ 📊 RESULTS DASHBOARD                                                            │
│ ┌─────────────────┐                                                             │
│ │ Card Layout     │                                                             │
│ │ • 4 metric cards│ ────┐                                                       │
│ │ • Color-coded   │     │ Solar, Trees, Water, Wind                            │
│ │ • Icons         │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ AI Recommend.   │                                                             │
│ │ • Parsed format │ ────┐                                                       │
│ │ • Collapsible   │     │ Structured recommendations                           │
│ │ • Bullet points │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│                                                                                 │
│ 📱 RESPONSIVE DESIGN                                                            │
│ ┌─────────────────┐                                                             │
│ │ Tailwind CSS    │                                                             │
│ │ • Mobile-first  │ ────┐                                                       │
│ │ • Grid system   │     │ Works on all devices                                 │
│ │ • Flexbox       │     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Loading States  │                                                             │
│ │ • Spinners      │ ────┐                                                       │
│ │ • Progress text │     │ User feedback                                        │
│ │ • Disabled forms│     │                                                       │
│ └─────────────────┘     │                                                       │
│                         ▼                                                       │
│ ┌─────────────────┐                                                             │
│ │ Error Handling  │                                                             │
│ │ • User-friendly │                                                             │
│ │ • Retry options │                                                             │
│ │ • Fallback UI   │                                                             │
│ └─────────────────┘                                                             │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## 🚀 Complete System Flow Explanation

### **Overall Application Flow - From Click to Results:**

When a user clicks on the map or searches for a location, here's exactly what happens in my sustainability analysis platform:

**1. Frontend Captures Coordinates:**
The React frontend captures latitude and longitude coordinates either from map clicks (Leaflet) or location search (Nominatim API). These coordinates are sent via a POST request to `/sustainability-result` endpoint on the FastAPI backend.

**2. Backend Orchestrates Parallel Analysis:**
The main `app.py` receives the coordinates and immediately triggers 4 analysis modules to run in parallel (not sequentially) for maximum speed. Each module specializes in one sustainability metric.

**3. The 4 Feature Calculations:**

**🌞 SOLAR ANALYSIS (solar_predictor.py):**
- **API Call:** Fetches 40+ years of daily solar radiation and temperature data from NASA Power API
- **Data Processing:** Creates advanced features like seasonal patterns (sin/cos encoding), moving averages (7-day, 30-day), and time-based features
- **Machine Learning:** Trains a CatBoost model with 1500 decision trees on historical data, then predicts 2024 solar potential
- **Result:** Outputs kWh/m²/day value and categorizes as "Excellent" (>5.0), "Good" (3.5-5.0), "Moderate" (2.0-3.5), or "Low" (<2.0)

**🌳 AFFORESTATION ANALYSIS (gee_afforestation.py):**
- **API Call:** Queries Google Earth Engine for Sentinel-2 satellite imagery (2020-2023) covering a 2km radius around the location
- **Image Processing:** Calculates NDVI using (NIR-Red)/(NIR+Red) formula, filters out cloudy images (<5% cloud cover)
- **Land Classification:** Identifies green zones (NDVI > 0.4) for existing vegetation and barren zones (NDVI < 0.2) for potential planting
- **Spatial Analysis:** Creates 500m buffer around green areas to find suitable planting locations near existing vegetation
- **Result:** Returns percentages of green cover, barren land, and tree planting potential with feasibility rating

**💧 WATER HARVESTING ANALYSIS (gee_water.py):**
- **Multiple API Calls:** 
  - NASA Power API for 40-year rainfall data and daily precipitation patterns
  - Google Earth Engine for soil texture classification (clay, sand, loam percentages)
  - Google Earth Engine for slope data from SRTM elevation models
- **Multi-factor Scoring:** Uses weighted algorithm combining rainfall score (40%), soil permeability score (35%), and slope score (25%)
- **Threshold Analysis:** Applies specific thresholds for each factor (rainfall >800mm, clay content for retention, slope <15° for collection)
- **Result:** Produces composite water harvesting feasibility score with detailed breakdown

**💨 WIND ENERGY ANALYSIS (windmill.py):**
- **API Calls:**
  - NASA Power API for wind speed data at 50-meter height (climatology data)
  - Google Earth Engine for terrain slope analysis
- **Multi-criteria Assessment:** Evaluates wind conditions (speed >4 m/s optimal), terrain suitability (slope <20°), and land availability
- **Weighted Calculation:** Combines wind score (50%), slope score (30%), and land suitability (20%) using mathematical formulas
- **Result:** Generates wind energy feasibility rating with specific recommendations

**4. AI Enhancement Layer:**
Once all 4 modules complete their analysis, the results are sent to Google Gemini AI with a structured prompt. The AI interprets the technical data and generates human-readable recommendations, practical next steps, and contextual advice based on the location's sustainability profile.

**5. Caching System:**
Throughout this process, the system checks in-memory cache first. If data for the same coordinates exists, it skips expensive API calls. NASA data (historical) caches perfectly, while satellite data caches for reasonable periods. Only AI recommendations are generated fresh each time.

**6. Response Assembly:**
The backend combines all 4 analysis results with AI recommendations into a structured JSON response containing numerical scores, feasibility categories, percentages, and actionable suggestions.

**7. Frontend Rendering:**
The React frontend receives this data and renders an interactive dashboard with 4 color-coded metric cards, a static map showing the analyzed location, and expandable AI recommendation sections.

### **Key Technical Strengths:**
- **Parallel Processing:** All 4 analyses run simultaneously, reducing total time from ~8 minutes to ~2-3 minutes
- **Smart Caching:** Prevents redundant API calls, improving performance by 90% for repeated locations  
- **Real-time ML:** CatBoost model trains and predicts on-demand for location-specific accuracy
- **Multi-source Integration:** Combines 3 different external APIs seamlessly with error handling
- **AI Enhancement:** Transforms complex technical data into actionable business insights

This architecture demonstrates full-stack development skills, API integration, machine learning implementation, satellite data processing, and user experience design - all working together in a production-ready sustainability analysis platform.

---

## 🎯 Interview Talking Points From This Diagram

### **1. System Overview:**
"I built a full-stack sustainability analysis platform with React frontend and Python backend, integrating multiple external APIs and machine learning."

### **2. Data Pipeline:**
"The system fetches 40+ years of climate data from NASA and real-time satellite imagery from Google Earth Engine, processes it through 4 specialized analysis modules."

### **3. Machine Learning:**
"I implemented a complete ML pipeline with feature engineering, CatBoost training, and real-time prediction for solar energy potential."

### **4. Architecture Decisions:**
"I used a modular architecture with caching for performance, parallel processing for speed, and AI enhancement for user experience."

### **5. Technical Challenges:**
"Key challenges included handling multiple external APIs, processing satellite imagery, implementing real-time ML training, and creating an intuitive user interface."

### **6. Scalability:**
"The system uses in-memory caching to reduce API calls, modular design for easy feature additions, and error handling for production reliability."

This diagram gives you a complete visual reference for your interview! You can walk through any part in detail and show deep understanding of your system architecture. 🚀
