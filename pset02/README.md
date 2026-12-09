# Pset 2: Data Structures and Mad Libs

In this assignment, I practiced tuples, lists, sets, and dictionaries.
I used dictionaries to store story templates and let users create
their own Mad Libs.

## Data Structures Cardio

`data_structures_cardio.py` contains eleven functions that:

- Get the third element of a tuple.
- Reverse a two-element tuple.
- Find a list's middle element, choosing the left middle for even lengths.
- Find unique list elements and check for duplicates.
- Check whether sets are supersets, subsets, or disjoint.
- Find the most frequent dictionary values, including ties.
- Check whether a key is in two dictionaries.
- Count how often each word appears in a string.

The functions check input types and raise errors for invalid inputs.

Run the file and its included tests from this folder:

```bash
python data_structures_cardio.py
```

All eleven test functions pass. A successful run prints `All tests passed!`.

## Mad Libs

`mad_libs.py` randomly chooses one of eleven story templates.
The player supplies words for the placeholders, and the program prints
the completed story with its author credit.

```bash
python mad_libs.py
```

Answers must contain 1 to 30 characters after extra spaces are removed.
The program keeps punctuation after placeholders and asks whether the
player wants another story. Enter `yes`, `y`, or another accepted yes
answer to continue; enter `no` or `exit` to stop.

## Updates

I completed the nine missing data-structure functions and added clear
error messages. I removed scratch comments, fixed incomplete stories
and punctuation, cleaned up indentation, and simplified repeated prompts
and replay logic.
