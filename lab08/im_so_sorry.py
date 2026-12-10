def blocks(n):
    return 0 if n <= 0 else blocks(n - 1) + n


def sum_of_digits(n):
    n = abs(n)
    return n if n < 10 else sum_of_digits(n // 10) + n % 10


def factorial(n):
    if n < 0:
        raise ValueError("Factorial requires a nonnegative integer")
    return 1 if n == 0 else n * factorial(n - 1)


def is_palindrome(s):
    return len(s) <= 1 or (s[0] == s[-1] and is_palindrome(s[1:-1]))


def print_count_down(n):
    if n <= 0:
        print("BOOM")
    else:
        print(n)
        print_count_down(n - 1)


if __name__ == "__main__":
    print("Blocks at height 8:", blocks(8))
    print("Digit sum of 1234:", sum_of_digits(1234))
    print("Factorial of 5:", factorial(5))
    print("Is racecar a palindrome?", is_palindrome("racecar"))
    print_count_down(3)
