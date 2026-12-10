def investment_value(start, interest_rate, tax_rate, deposit, years,
                     compounds_per_year=1):
    if type(compounds_per_year) is not int or compounds_per_year <= 0:
        raise ValueError("Compounding frequency must be a positive integer")
    balance = start
    for _ in range(years * compounds_per_year):
        interest = balance * interest_rate / compounds_per_year
        balance += interest * (1 - tax_rate) + deposit / compounds_per_year
    return balance


def years_to_reach_goal(start, interest_rate, tax_rate, deposit, goal):
    years, balance = 0, start
    while balance < goal:
        new_balance = balance + balance * interest_rate * (1 - tax_rate) + deposit
        if new_balance <= balance:
            raise ValueError("These settings cannot reach the goal")
        balance = new_balance
        years += 1
    return years


def fast_investment_value(start, interest_rate, years, compounds_per_year=1):
    if type(compounds_per_year) is not int or compounds_per_year <= 0:
        raise ValueError("Compounding frequency must be a positive integer")
    return start * (1 + interest_rate / compounds_per_year) ** (
        years * compounds_per_year
    )


if __name__ == "__main__":
    for frequency in (1, 2, 4, 12):
        loop_value = investment_value(1000, 0.05, 0, 0, 10, frequency)
        formula_value = fast_investment_value(1000, 0.05, 10, frequency)
        print(f"{frequency} times/year: loop ${loop_value:,.2f}, "
              f"formula ${formula_value:,.2f}")
