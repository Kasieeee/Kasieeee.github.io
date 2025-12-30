# main.py
from load_cities import load_capitals
from genetic_algorithm import genetic_algorithm
from visualize import plot_route
from export_route import export_route

CSV_FILE = "country.csv"

def main():
    cities = load_capitals(CSV_FILE)

    print(f"🎄 Loaded {len(cities) - 1} capital cities")

    route, dist = genetic_algorithm(cities)

    print(f"\n🎁 Total Distance: {dist:,.2f} km")
    plot_route(route, cities)
    export_route(route, cities)

if __name__ == "__main__":
    main()
