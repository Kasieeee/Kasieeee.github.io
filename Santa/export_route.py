import json

def export_route(route, cities, filename="route.json"):
    data = {
        "route": [
            {
                "city": city,
                "latitude": cities[city][0],
                "longitude": cities[city][1]
            }
            for city in route
        ]
    }

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print(f"✅ Route exported to {filename}")
