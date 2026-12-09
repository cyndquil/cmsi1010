from math import radians
from Tree.core import Tree
from PIL import Image

background_color = (255, 250, 225)
forest = Image.new("RGB", (1500, 700), background_color)

# Each tree has a different size, angle, or leaf color.
settings = [
    (180, 25, (255, 215, 60)),
    (230, 32, (245, 190, 40)),
    (200, 28, (255, 225, 100)),
    (250, 35, (235, 175, 30)),
    (190, 30, (255, 210, 75)),
]

for index, (height, angle, leaf_color) in enumerate(settings):
    branches = [
        (0.65, radians(-angle)),
        (0.60, radians(0)),
        (0.65, radians(angle)),
    ]

    tree = Tree(
        pos=(0, 0, 0, -height),
        branches=branches,
        sigma=(0.03, 0.02),
    )
    tree.grow(8)
    tree.move_in_rectangle()

    image = Image.new("RGB", tree.get_size(), background_color)

    branch_gradient = (
        100, 65, 25,
        200, 145, 40,
    )
    tree.draw_on(image, branch_gradient, leaf_color, 25)

    # Fit each tree into its own space while keeping its proportions.
    image.thumbnail((290, height * 2))

    x = index * 300 + (300 - image.width) // 2
    y = 650 - image.height
    forest.paste(image, (x, y))

forest.save("forest.png")
forest.show()