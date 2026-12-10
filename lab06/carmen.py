import random
from haversine import haversine
from geography import countries


def random_country_name():
    # Select a random country name from the key in the countries dictionary we imported.
    # We have to convert the keys to a list, because random.choice() only works on lists,
    # and the keys of a dictionary are (surprisingly!) not a list in Python.
    return random.choice(list(countries.keys()))


def random_hint(country):
    match random.choice(["capital", "region", "landmark", "distance"]):
        case "capital":
            hint = "whose capital is " + country["capital"]
        case "region":
            hint = "in " + country["region"]
        case "landmark":
            hint = "where you can find " + random.choice(country["landmarks"])
        case "distance":
            los_angeles = (34.0522, -118.2437)
            from_LA = haversine(los_angeles, country["coordinates"], unit="km")
            hint = "approximately " + f"{from_LA:.0f}" + " km from Los Angeles"
    return "Carmen is in a country " + hint


current_country_name = random_country_name()
correct_guesses = 0
incorrect_guesses = 0
while True:
    country = countries[current_country_name]
    print("Guess where Carmen is, or say 'hint' or 'exit'.")
    guess = input("Where are you going to look? ").strip().lower()
    if guess == current_country_name:
        correct_guesses += 1
        print("She was here, but you missed her by one hour!")
        print(f"Correct: {correct_guesses} | Incorrect: {incorrect_guesses}")
        current_country_name = random_country_name()
    elif guess == "hint":
        print(random_hint(country))
    elif guess == "exit":
        print(f"Final score: {correct_guesses} correct, {incorrect_guesses} incorrect")
        print("Thank you for playing!")
        break
    else:
        incorrect_guesses += 1
        print("Oh no, she’s not here!")
        print(f"Correct: {correct_guesses} | Incorrect: {incorrect_guesses}")
