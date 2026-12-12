# Lab 17: Farmers Markets

I analyzed the farmers-market CSV using plain Python and Pandas.

## Completed Challenges

1. Added queries for cities with multiple markets, the state with the most
   markets, average markets per state, SNAP percentages, and common products.
2. Added a custom query for markets selling both honey and flowers.
3. Used itertools.groupby to group and count markets by state and city.
4. Added Pandas versions of the city, state, average, SNAP, and custom queries.

Run `python markets.py` or `python markets_pandas.py`.
Both programs print summaries and save a yellow chart.

Cities are grouped with their states so cities with the same name in different
states are not mixed together. SNAP percentages count Y entries out of all
markets in each state. The results describe the supplied dataset, not current listings.
