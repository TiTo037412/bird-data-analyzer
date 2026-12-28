from pathlib import Path

import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
PARQUET_FILE = BASE_DIR / "obs_aves_ebird_v1.parquet"


def main():
    try:
        lat = float(input("Enter latitude coordinate: "))
        lon = float(input("Enter longitude coordinate: "))
        radius = float(input("Enter radius in kilometers: "))
    except ValueError:
        print(
            "Invalid input. Please enter numeric values for latitude, longitude, and radius."
        )
        return

    if not (-90 <= lat <= 90 and -180 <= lon <= 180 and radius > 0):
        print("Latitude must be -90 to 90, longitude -180 to 180, and radius above 0.")
        return

    df = pd.read_parquet(PARQUET_FILE, columns=["latitude", "longitude", "common_name"])
    dist = haversine_km(lat, lon, df["latitude"], df["longitude"])
    df = df[dist <= radius]

    bird_occurences = df["common_name"].value_counts()
    if bird_occurences.empty:
        print("No bird occurrences found within the specified radius.")
    else:
        bird_occurences.to_json("species_near.json", indent=2, force_ascii=False)


def haversine_km(lat1, lon1, lat2, lon2):
    EARTH_RADIUS_KM = 6371
    lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = np.sin(dlat / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2) ** 2
    return 2 * EARTH_RADIUS_KM * np.arcsin(np.sqrt(a))


if __name__ == "__main__":
    main()
