import sys


def minimum_moves(n):
    if type(n) is not int or n < 0:
        raise ValueError("The number of disks must be a nonnegative integer")
    return 2 ** n - 1


def move(n, source, destination, auxiliary):
    """Print numbered legal moves and show each rod after every move."""
    rods = {source: list(range(n, 0, -1)), destination: [], auxiliary: []}
    count = 0

    def transfer(size, start, finish, spare):
        nonlocal count
        if size <= 0:
            return
        transfer(size - 1, start, spare, finish)
        disk = rods[start].pop()
        rods[finish].append(disk)
        count += 1
        print(f"{count}. Move disk {disk} from {start} to {finish}")
        print(" | ".join(f"{name}: {disks}" for name, disks in rods.items()))
        transfer(size - 1, spare, finish, start)

    transfer(n, source, destination, auxiliary)
    print(f"Total moves: {count}; minimum required: {minimum_moves(n)}")
    return count


def main():
    try:
        if len(sys.argv) != 2:
            raise ValueError("Usage: python hanoi.py NUMBER_OF_DISKS")
        n = int(sys.argv[1])
        if not 1 <= n <= 12:
            raise ValueError("Choose between 1 and 12 disks")
        move(n, "A", "B", "C")
    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
