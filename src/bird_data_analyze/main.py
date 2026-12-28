import argparse
from pathlib import Path

from bird_data_analyze.bird_analyzer import BirdAnalyzer

BASE_DIR = Path(__file__).resolve().parent.parent  # /src
PARQUET_FILE = BASE_DIR / "obs_aves_ebird_v1.parquet"


def main():  # bird analyzer
    parser = argparse.ArgumentParser(
        prog="birds",
        description="Analyze bird sightings data from a Parquet file. Default length is 10 names",
    )
    subparser = parser.add_subparsers(dest="command", required=True)

    # Search for bird by lon and lat (Near)
    p_near = subparser.add_parser(
        "near",
        help="Search for birds near a specific location. Default radius is 10 km. Leave everything blank to search for all birds.",
    )
    p_near.add_argument("--lat", type=float, help="Latitude of the location.")
    p_near.add_argument("--lon", type=float, help="Longitude of the location.")
    p_near.add_argument(
        "--radius",
        type=float,
        help="Radius in kilometers to search for birds.",
    )

    # Search for most common name (Common)
    p_common = subparser.add_parser(
        "common", help="Search for the most common bird names."
    )
    p_common.add_argument(
        "--top", type=int, help="Number of top common names to display."
    )

    # List species of bird that was spotted near a location
    p_spotted_at = subparser.add_parser(
        "spotted_at", help="List species of birds that were spotted near a location."
    )
    p_spotted_at.add_argument("--lat", type=float, help="Latitude of the location.")
    p_spotted_at.add_argument("--lon", type=float, help="Longitude of the location.")
    p_spotted_at.add_argument(
        "--radius", type=float, help="Radius in kilometers to search for birds."
    )

    args = parser.parse_args()
    analyzer = BirdAnalyzer(PARQUET_FILE)

    match args.command:
        case "near":
            analyzer.get_sighting(
                lon=args.lon, lat=args.lat, radius=args.radius
            ).save_as_image()
        case "common":
            analyzer.common_names(args.top).save_as_json()
        case "spotted_at":
            analyzer.spotted_at(
                lon=args.lon, lat=args.lat, radius=args.radius
            ).save_as_json()


if __name__ == "__main__":
    main()
