from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DATA_FILE = Path(__file__).resolve().parent / "farmers_markets.csv"
markets = pd.read_csv(DATA_FILE, dtype=str).fillna("")
markets = markets.apply(lambda column: column.str.strip())


def cities_with_multiple_markets():
    counts = markets[markets["city"] != ""].groupby(["State", "city"]).size()
    return counts[counts > 1].to_dict()


def state_with_most_markets():
    counts = markets["State"].value_counts()
    return counts.index[0], int(counts.iloc[0])


def average_markets_per_state():
    return float(markets["State"].value_counts().mean())


def highest_snap_percentage():
    percentages = (markets["SNAP"] == "Y").groupby(markets["State"]).mean() * 100
    state = percentages.idxmax()
    return state, float(percentages.loc[state])


def honey_and_flower_markets():
    selected = markets[(markets["Honey"] == "Y") & (markets["Flowers"] == "Y")]
    return selected["MarketName"].tolist()


def plot_market_histogram(show=True):
    fig, ax = plt.subplots(figsize=(13, 6), layout="constrained", facecolor="#fff9df")
    markets["State"].value_counts().plot(kind="bar", color="#e5b719", ax=ax)
    ax.set(xlabel="State", ylabel="Number of farmers markets", title="Farmers Markets with Pandas")
    ax.tick_params(axis="x", labelsize=8)
    fig.savefig(DATA_FILE.with_name("markets_pandas.png"), dpi=150)
    if show:
        plt.show()
    return fig


if __name__ == "__main__":
    print("State with most markets:", state_with_most_markets())
    print("Average per state:", round(average_markets_per_state(), 2))
    print("Highest SNAP percentage:", highest_snap_percentage())
    print("Cities with multiple markets:", len(cities_with_multiple_markets()))
    plot_market_histogram()
