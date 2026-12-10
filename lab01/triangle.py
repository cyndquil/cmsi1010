def print_triangle(character, lines):
    for count in range(1, lines + 1):
        print(character * count)


def print_growing_triangles(character, maximum_size=20):
    """Print triangles with sizes 1 through maximum_size."""
    for size in range(1, maximum_size + 1):
        print_triangle(character, size)
        print()


def print_odd_triangle(character, lines):
    """Increase the number of characters by two on each line."""
    for count in range(1, 2 * lines, 2):
        print(character * count)


def print_upside_down_triangle(character, lines):
    for count in range(lines, 0, -1):
        print(character * count)


if __name__ == "__main__":
    print("Triangles from size 1 to 20:")
    print_growing_triangles("*", 20)
    print("Two more characters per line:")
    print_odd_triangle("*", 5)
    print("Upside-down triangle:")
    print_upside_down_triangle("*", 5)
