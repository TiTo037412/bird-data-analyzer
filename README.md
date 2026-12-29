# Bird Data Analyzer

## Set Up
2. Download the dataset `obs_aves_ebird_v1.parquet` and put it here:

   ```
   src/obs_aves_ebird_v1.parquet
   ```

## Usage

Coordinates are in decimal degrees: latitude from -90 to 90, longitude from -180 to 180.
Radius is in kilometres and must be above 0. If `--radius` is left out, it defaults to 10 km.

To see all commands and their options:

```
uv run python src/bird_data_analyze/main.py --help
uv run python src/bird_data_analyze/main.py <command> --help
```

### `common`: most common species

Finds the species with the most sightings and saves them to `common_names.json`.

```
uv run python src/bird_data_analyze/main.py common
uv run python src/bird_data_analyze/main.py common --top 20
```

The default option for --top is 10

Output, `common_names.json` (species name: number of sightings):

```json
{
  "Mallard": 744963,
  ...
}
```

### `near`: sightings by month

Draws a bar chart of the number of sightings in each month and saves it as `sightings_by_month.png`.

All sightings in the dataset:

```
uv run python src/bird_data_analyze/main.py near
```

Only sightings within a radius of a location:

```
uv run python src/bird_data_analyze/main.py near --lat 12.08 --lon 52.208
uv run python src/bird_data_analyze/main.py near --lat 12.08 --lon 52.208 --radius 5
```

--radius is optional and defaults to 10 km.

Give both `--lat` and `--lon`, or neither. Months with no sightings are shown as 0.

### `spotted_at`: species seen near a location

Lists every species that has been seen within the radius of a location and saves the list to `spotted_at.json`.

```
uv run python src/bird_data_analyze/main.py spotted_at --lat 12.08 --lon 52.208
uv run python src/bird_data_analyze/main.py spotted_at --lat 12.08 --lon 52.208 --radius 25
```

--radius is optional and defaults to 10 km. 

Give both `--lat` and `--lon`, or neither.

Output, `spotted_at.json`: the species names in alphabetical order.

### `species_near.py`: species and sighting counts near a location

A separate script that asks for a location and radius, then saves every species seen within that radius, with how many times each was seen, to `species_near.json`.

```
uv run python src/bird_data_analyze/species_near.py
```

It asks for the input:

```
Enter latitude coordinate: 12.08
Enter longitude coordinate: 52.208
Enter radius in kilometers: 10
```

Output, `species_near.json` (species name: number of sightings, most seen first):

```json
{
  "Abd al Kuri Sparrow": 12,
  "Sooty Gull": 9,
  ...
}
```

If nothing was recorded within the radius, it prints a message instead of saving a file.

## Notes

- Distances are calculated with the haversine formula (straight-line distance over the Earth's surface).
- Loading the parquet file can take a while and needs a fair amount of RAM, because the dataset is large.
