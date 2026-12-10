# Lab 11: The Real Deal

I used a frozen dataclass for cards and functions for decks and hands.

## Completed Challenges

1. Added a function to deal two five-card hands from one shuffled deck.
2. Added a general deal function with type, size, and deck-capacity checks.
3. Added tests for unique cards, valid sizes, invalid input, and round-robin dealing.

Run `python -m pytest card_test.py`.
Dealing goes one card per player each round, with no card used twice.
