from dataclasses import dataclass
from random import shuffle


@dataclass(frozen=True)
class Card:
    suit: str
    rank: int

    def __post_init__(self):
        if self.suit not in ("S", "H", "D", "C"):
            raise ValueError("suit must be one of 'S', 'H', 'D', 'C'")
        if type(self.rank) is not int or self.rank not in range(1, 14):
            raise ValueError("rank must be an integer between 1 and 13")

    def __str__(self):
        suit_str = {"S": "♠", "H": "♥", "D": "♦", "C": "♣"}[self.suit]
        rank_str = {1: "A", 11: "J", 12: "Q", 13: "K"}.get(
            self.rank, str(self.rank))
        return f"{rank_str}{suit_str}"


def standard_deck():
    return [Card(suit, rank) for suit in "SHDC" for rank in range(1, 14)]


def shuffled_deck():
    cards = standard_deck()
    shuffle(cards)
    return cards


def deal_one_five_card_hand():
    deck = shuffled_deck()
    return set(deck[:5])


def deal(number_of_hands, cards_per_hand):
    """Deal round-robin into separate hands without reusing cards."""
    if type(number_of_hands) is not int or type(cards_per_hand) is not int:
        raise TypeError("Hand count and cards per hand must be integers")
    if number_of_hands <= 0 or cards_per_hand <= 0:
        raise ValueError("Hand count and cards per hand must be positive")
    if number_of_hands * cards_per_hand > 52:
        raise ValueError("There are only 52 cards in a deck")
    deck = shuffled_deck()
    hands = [set() for _ in range(number_of_hands)]
    for round_number in range(cards_per_hand):
        for player in range(number_of_hands):
            hands[player].add(deck[round_number * number_of_hands + player])
    return hands


def deal_two_five_card_hands():
    """Return two five-card hands drawn from the same shuffled deck."""
    return deal(2, 5)
