# visualize.py
import matplotlib.pyplot as plt

def plot_route(route, cities, label_step=10):
    lats = [cities[c][0] for c in route] + [cities[route[0]][0]]
    lons = [cities[c][1] for c in route] + [cities[route[0]][1]]

    plt.figure(figsize=(14, 7))
    plt.plot(lons, lats, marker="o", linewidth=1)

    for i, city in enumerate(route):
        if i % label_step == 0:
            plt.text(cities[city][1], cities[city][0], city, fontsize=7)

    plt.title("🎅 Santa’s Global Capital Delivery Route")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.grid(True)
    plt.show()
