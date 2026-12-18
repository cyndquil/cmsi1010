from cards import deal, poker_classification

while True:
    response = input("Enter the number of players (2-10): ")
    response = response.strip().lower()

    if response == "bye" or response == "exit":
        break

    try:
        number_of_players = int(response)

    except ValueError:
        print("Please enter a whole number from 2 to 10.")
        continue

    if number_of_players < 2 or number_of_players > 10:
        print("Please enter a number from 2 to 10.")
        continue

    hands = deal(number_of_players, 5)

    for hand in hands:
        card_names = []
        for card in hand:
            card_names.append(str(card))

        hand_text = " ".join(card_names)
        classification = poker_classification(hand)
        print(hand_text + " is a " + classification)
