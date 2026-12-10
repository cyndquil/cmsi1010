# Lab 7: Securing the Bag

I calculated investment balances and the time needed to reach a savings goal.

## Completed Challenges

1. Added an interactive interest app with formatted currency results.
2. Added multiple compounding periods per year to the balance calculation.
3. Added a fast compound-interest formula and compared it with the loop.

Run `python interest.py` for annual, semiannual, quarterly, and monthly examples.
Run `python interest_app.py` for the interactive app.

Annual deposits are split evenly across compounding periods. The fast formula
is for investments without taxes or deposits. Currency formatting uses the
configured locale, with a dollar-format fallback if it is unavailable.
