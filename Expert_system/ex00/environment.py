import math
import random
import sys
import time


SEASON_SETTINGS = {
    "spring": {"base": 12.0, "amplitude": 5.0, "minimum": 5.0, "maximum": 17.0},
    "summer": {"base": 24.0, "amplitude": 7.0, "minimum": 17.0, "maximum": 31.0},
    "autumn": {"base": 15.0, "amplitude": 5.5, "minimum": 7.0, "maximum": 20.0},
    "winter": {"base": 5.0, "amplitude": 4.0, "minimum": -3.0, "maximum": 9.0},
}


def resolve_season(argument):
    normalized = argument.lower()
    if normalized.isdigit():
        season_number = int(normalized)
        seasons = ["spring", "summer", "autumn", "winter"]
        if 1 <= season_number <= 4:
            return seasons[season_number - 1]
        return None

    for season_name in SEASON_SETTINGS:
        if normalized == season_name:
            return season_name
    return None


def generate_temperature(season, slice_number):
    settings = SEASON_SETTINGS[season]

    angle = 2 * math.pi * slice_number / 48
    daily_curve = settings["base"] + settings["amplitude"] * math.sin(angle - math.pi / 2)

    random_variation = random.uniform(-0.35, 0.35)
    temperature = daily_curve + random_variation
    return round(max(settings["minimum"], min(settings["maximum"], temperature)), 2)


def main():
    if len(sys.argv) != 2:
        print("Usage: python environment.py <spring|summer|autumn|winter>")
        return 1

    season = resolve_season(sys.argv[1])
    if season is None:
        print("Error: season must be spring, summer, autumn, winter, or 1-4.")
        return 1

    for slice_number in range(48):
        temperature = generate_temperature(season, slice_number)
        print(temperature)
        sys.stdout.flush()
        time.sleep(1)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())