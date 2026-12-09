# Lab 13: Painting Like Piet

I used Pygame and recursion to create Mondrian-style art.
I experimented with colors, depth, spacing, and line thickness.
I also added a pastel palette and a circle version.

Run `python rectangles.py` or `python piet.py`.

## Controls

- Click or R: new painting
- Up/Down: more or fewer splits
- [ / ]: thinner or thicker outlines
- , / .: smaller or larger minimum rectangle sizes
- P: classic or pastel colors
- C: rectangles or circles
- S: save as my_painting.png
- Escape: close the window

## Challenge Notes

- Higher depth allows more splits and smaller shapes, until the size limit stops them.
- Larger padding limits splitting and keeps regions larger.
- Thicker lines make the outlines more noticeable.
- Repeating white in the palette makes white more likely.
- Circles leave background space between the shapes.

The comparison images show these settings with the same random seed.
