import csv
from collections import Counter
from itertools import groupby
from pathlib import Path

import matplotlib.pyplot as plt

DATA_FILE = Path(__file__).resolve().parent / "farmers_markets.csv"
with DATA_FILE.open(encoding="utf-8-sig", newline="") as file:
    markets = [{key: value.strip() for key, value in row.items()}
               for row in csv.DictReader(file)]

PRODUCTS = ["Tofu", "Bakedgoods", "Cheese", "Crafts", "Flowers", "Eggs", "Seafood",
            "Herbs", "Vegetables", "Honey", "Jams", "Maple", "Meat", "Nursery",
            "Nuts", "Plants", "Poultry", "Prepared", "Soap", "Trees", "Wine",
            "Coffee", "Beans", "Fruits", "Grains", "Juices", "Mushrooms",
            "PetFood", "WildHarvested"]


def california_market_names():
    return [m["MarketName"] for m in markets if m["State"] == "California"]


def alaska_market_names():
    return [m["MarketName"] for m in markets if m["State"] == "Alaska"]


def market_counts_by_state():
    return dict(Counter(m["State"] for m in markets))


def cities_with_multiple_markets():
    counts = Counter((m["State"], m["city"]) for m in markets if m["city"])
    return {city: count for city, count in counts.items() if count > 1}


def state_with_most_markets():
    return max(market_counts_by_state().items(), key=lambda pair: pair[1])


def average_markets_per_state():
    counts = market_counts_by_state()
    return sum(counts.values()) / len(counts)


def highest_snap_percentage():
    totals = market_counts_by_state()
    accepts = Counter(m["State"] for m in markets if m["SNAP"] == "Y")
    percentages = {state: 100 * accepts[state] / total for state, total in totals.items()}
    return max(percentages.items(), key=lambda pair: pair[1])


def most_common_products():
    counts = {product: sum(m[product] == "Y" for m in markets) for product in PRODUCTS}
    return sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))


def honey_and_flower_markets():
    return [m["MarketName"] for m in markets if m["Honey"] == m["Flowers"] == "Y"]


def cities_with_multiple_markets_groupby():
    """Sort by state and city before using itertools.groupby."""
    key = lambda market: (market["State"], market["city"])
    result = {}
    for city, group in groupby(sorted(markets, key=key), key=key):
        count = sum(1 for _ in group)
        if city[1] and count > 1:
            result[city] = count
    return result


def plot_market_histogram(show=True):
    counts = sorted(market_counts_by_state().items(), key=lambda pair: pair[1], reverse=True)
    fig, ax = plt.subplots(figsize=(13, 6), layout="constrained", facecolor="#fff9df")
    ax.bar([state for state, _ in counts], [count for _, count in counts], color="#e5b719")
    ax.tick_params(axis="x", labelrotation=90, labelsize=8)
    ax.set(xlabel="State", ylabel="Number of farmers markets", title="Farmers Markets by State")
    fig.savefig(DATA_FILE.with_name("markets_by_state.png"), dpi=150)
    if show:
        plt.show()
    return fig


if __name__ == "__main__":
    print("State with most markets:", state_with_most_markets())
    print("Average per state:", round(average_markets_per_state(), 2))
    print("Highest SNAP percentage:", highest_snap_percentage())
    print("Most common products:", most_common_products()[:5])
    print("Cities with multiple markets:", len(cities_with_multiple_markets()))
    print("Honey and flower markets:", len(honey_and_flower_markets()))
    plot_market_histogram()
