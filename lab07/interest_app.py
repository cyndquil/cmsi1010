import locale
import math

from interest import investment_value, years_to_reach_goal


def money(value):
    try:
        return locale.currency(value, grouping=True)
    except ValueError:
        return f"${value:,.2f}"


def main():
    try:
        locale.setlocale(locale.LC_ALL, "")
    except locale.Error:
        pass
    print("Welcome to the interest app!")
    while True:
        choice = input("Choose balance, goal, or exit: ").strip().lower()
        if choice in {"exit", "bye"}:
            break
        if choice not in {"balance", "goal"}:
            print("Please choose balance, goal, or exit.")
            continue
        try:
            start = float(input("Starting balance: "))
            rate = float(input("Annual interest rate (0.05 means 5%): "))
            tax = float(input("Tax rate on interest (0.20 means 20%): "))
            deposit = float(input("Annual deposit: "))
            if (not all(math.isfinite(v) for v in (start, rate, tax, deposit))
                    or min(start, rate, deposit) < 0 or not 0 <= tax <= 1):
                raise ValueError("Use nonnegative amounts and a tax rate from 0 to 1")
            if choice == "balance":
                years = int(input("Number of years: "))
                frequency = int(input("Compounds per year (1, 4, 12, etc.): "))
                if years < 0:
                    raise ValueError("Years cannot be negative")
                result = investment_value(start, rate, tax, deposit, years, frequency)
                print("Final balance:", money(result))
            else:
                goal = float(input("Goal balance: "))
                if not math.isfinite(goal) or goal < 0:
                    raise ValueError("Use a finite, nonnegative goal")
                print("Years needed:", years_to_reach_goal(start, rate, tax, deposit, goal))
        except (ValueError, OverflowError) as error:
            print(f"Please check your values: {error}")


if __name__ == "__main__":
    main()
