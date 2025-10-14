# Script to train a CatBoost model for solar prediction using data from multiple locations across India
# Save this as train_pretrained_solar_model.py in your server/ directory and run it once

import os
import pandas as pd
from solar_predictor import train_catboost
from data_loader import get_nasa_solar_data


# Define a denser grid of lat/lon points covering India (every 2 degrees)
latitudes = list(range(8, 34, 2))      # 8, 10, 12, ..., 32
longitudes = list(range(68, 94, 2))    # 68, 70, 72, ..., 92

all_dfs = []
for lat in latitudes:
    for lon in longitudes:
        print(f"Fetching data for lat={lat}, lon={lon}")
        df = get_nasa_solar_data(lat, lon)
        if df is not None and not df.empty:
            all_dfs.append(df)
        else:
            print(f"No data for lat={lat}, lon={lon}")

if not all_dfs:
    raise RuntimeError("No data fetched for any location. Check your data_loader or NASA API.")

# Combine all data
full_df = pd.concat(all_dfs, ignore_index=True)
print(f"Total rows in combined dataset: {len(full_df)}")

# Train the model
model = train_catboost(full_df)

# Save the model
output_dir = os.path.join(os.path.dirname(__file__), "catboost_info")
os.makedirs(output_dir, exist_ok=True)
model_path = os.path.join(output_dir, "catboost_model.cbm")
model.save_model(model_path)
print(f"Pretrained CatBoost model saved to {model_path}")
