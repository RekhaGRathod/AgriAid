import os
import requests

def download_file(url, target_path):
    print(f"Downloading {url} to {target_path}...")
    try:
        response = requests.get(url)
        response.raise_for_status()
        with open(target_path, 'wb') as f:
            f.write(response.content)
        print(f"Successfully downloaded {target_path}")
    except Exception as e:
        print(f"Error downloading {url}: {e}")

# Base paths
base_dir = r"c:\Users\Rekha\OneDrive\Desktop\Flight price\AgriAid\static\datasets"
os.makedirs(base_dir, exist_ok=True)

# 1. Crop Recommendation Dataset
crop_rec_url = "https://raw.githubusercontent.com/aakashr02/Crop-Recommendation/main/data/Crop_recommendation.csv"
download_file(crop_rec_url, os.path.join(base_dir, "crop_recommendation.csv"))

# 2. Fertilizer Recommendation Dataset (Finding one...)
# Using a common one from a reputable source if possible
fert_url = "https://raw.githubusercontent.com/glider-p/Fertilizer-Recommendation-System/main/Fertilizer%20Prediction.csv"
download_file(fert_url, os.path.join(base_dir, "fertilizer_prediction.csv"))

# 3. Crop Prices (23 files from rahuldkjain/Crop_Prediction)
crops = [
    "Arhar", "Bajra", "Barley", "Copra", "Cotton", "Gram", "Groundnut", "Jowar", 
    "Jute", "Maize", "Masoor", "Moong", "Niger", "Paddy", "Ragi", "Rape", 
    "Safflower", "Sesamum", "Soyabean", "Sugarcane", "Sunflower", "Urad", "Wheat"
]

price_base_url = "https://raw.githubusercontent.com/rahuldkjain/Crop_Prediction/master/static/"

for crop in crops:
    url = f"{price_base_url}{crop}.csv"
    download_file(url, os.path.join(base_dir, f"{crop}.csv"))

print("All downloads completed.")
