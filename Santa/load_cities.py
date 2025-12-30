# load_cities.py
import csv

def load_capitals(csv_file):
    cities = {"North Pole": (90.0, 0.0)}

    with open(csv_file, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            city = row["Capital City"]
            lat = float(row["Latitude"])
            lon = float(row["Longitude"])
            cities[city] = (lat, lon)

    return cities