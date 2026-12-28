import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import StrMethodFormatter

EARTH_RADIUS_KM = 6371


class BirdAnalyzer:
    def __init__(self, parquet_file):
        self.parquet_file = parquet_file
        self.plot_exist = False
        self.json_output = None
        self.json_name = None

    def display(self):
        if self.plot_exist:
            plt.show()

    def haversine_km(self, lat1, lon1, lat2, lon2):
        lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        a = np.sin(dlat / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2) ** 2
        return 2 * EARTH_RADIUS_KM * np.arcsin(np.sqrt(a))

    def valid_input(self, lat, lon, radius):
        return -90 <= lat <= 90 and -180 <= lon <= 180 and radius > 0

    def get_sighting(self, lon=None, lat=None, radius=None):
        radius = radius if radius is not None else 10  # Default radius is 10 km
        has_location = lon is not None and lat is not None
        if has_location and not self.valid_input(lat, lon, radius):
            print(
                "Latitude must be -90 to 90, longitude -180 to 180, and radius above 0."
            )
            return self

        df = pd.read_parquet(
            self.parquet_file, columns=["latitude", "longitude", "observed_on"]
        )

        if has_location:
            dist = self.haversine_km(lat, lon, df["latitude"], df["longitude"])
            df = df[
                dist <= radius
            ]  # Create a true/false series then keeps only the true rows

        months = pd.to_datetime(
            df["observed_on"]
        ).dt.month  # Creates a series of only the months
        monthly_counts = (
            months.value_counts().sort_index().reindex(range(1, 13), fill_value=0)
        )
        monthly_counts.plot(kind="bar", color="skyblue", edgecolor="black")

        plt.xlabel("Month")
        plt.ylabel("Number of Bird Sightings")
        plt.gca().yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
        plt.title("Bird Sightings by Month")
        self.plot_exist = True

        return self

    def save_as_image(self):
        if self.plot_exist:
            plt.savefig("sightings_by_month.png", dpi=150)

        return self

    def get(self):
        if self.json_output is not None:
            print(self.json_output)

    def common_names(self, top=None):
        top = top if top is not None else 10  # Default length is 10 names
        df = pd.read_parquet(self.parquet_file, columns=["common_name"])
        self.json_name = "common_names"
        self.json_output = df["common_name"].value_counts().head(top)

        return self

    def save_as_json(self):
        if self.json_output is not None and isinstance(self.json_output, pd.Series):
            self.json_output.to_json(
                f"{self.json_name}.json", indent=2, force_ascii=False
            )
        else:
            print("No data to save as JSON.")

        return self

    def spotted_at(self, lon=None, lat=None, radius=None):
        radius = radius if radius is not None else 10  # Default radius is 10 km
        has_location = lon is not None and lat is not None

        if has_location and not self.valid_input(lat, lon, radius):
            print(
                "Latitude must be -90 to 90, longitude -180 to 180, and radius above 0."
            )
            return self

        df = pd.read_parquet(
            self.parquet_file, columns=["latitude", "longitude", "common_name"]
        )

        if has_location:
            dist = self.haversine_km(lat, lon, df["latitude"], df["longitude"])
            df = df[dist <= radius]

        self.json_name = "spotted_at"
        self.json_output = (
            df["common_name"].dropna().drop_duplicates().sort_values(ignore_index=True)
        )

        return self
