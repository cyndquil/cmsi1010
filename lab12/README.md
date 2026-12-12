# Lab 12: Fractal Forest

I used the Tree library to create fluffy yellow trees.

## Completed Challenges

1. Wrote an explanation of branch scales and angles below.
2. Experimented with sigma for small variations in lengths and angles.
3. Created a forest containing five different trees.

## Branch Parameters

A branch entry contains a scale and an angle. A scale of 0.65 makes a branch
65% as long as its parent. radians(-30) turns it 30 degrees relative to its
parent in one direction. Adding a third branch makes the canopy fuller.

Sigma is a pair: the first value varies lengths, and the second varies angles.
Small values such as (0.03, 0.02) keep the tree recognizable while making its
branches less symmetrical. Larger values make the variation more noticeable.

Run `python tree.py` or `python forest.py`.
The programs save tree.png and forest.png.
