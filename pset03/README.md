# Pset 3: Classes and Poker

This assignment practices classes and a poker game built from multiple files.

## Files

- classes_cardio.py: Rectangle, Circle, Song, and Playlist exercises.
- cards.py: card objects, decks, dealing, and poker-hand classification.
- cards_test.py: tests for the card module.
- poker_game.py: an interactive game for 2 to 10 players.

## Current Progress

The card module passes all 10 supplied test functions.
The four classes and the interactive poker game still need to be written.

## Remaining Work

- Rectangle needs width, height, area, perimeter, and the tested text format.
- Circle needs radius, area, circumference, and the tested text format.
- Song needs title, artist, duration, a text format, and a play method.
- Playlist needs its own song list, add/play methods, and the tested text format.
- The poker game needs a loop that accepts 2 to 10 players, deals five cards
  per person, prints each hand and its classification, and accepts bye/exit.
- Validate numeric input without crashing and remove starter instructions
  before submitting.

## Review Notes

Passing the card tests is a good start, but the rank check currently accepts
whole-number floats such as 3.0. Review the integer requirement as well.
The supplied tests do not cover every invalid poker hand or every hand type.

## Personal Touches

I can choose a welcome message for the poker game and make a separate example
playlist with favorite songs, while keeping the required test examples intact.

## Tests

From this folder, run:

```bash
python -m pytest classes_cardio.py cards_test.py
```

The assignment permits AI review and suggestions, but the final code must be
written by the student. I will use the tests and review feedback to finish it.
