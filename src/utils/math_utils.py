"""Mathematical utility functions."""

import math


def factorial(n):
    """Calculate the factorial of a non-negative integer."""
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n < 0:
        raise ValueError("Input must be non-negative")
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def fibonacci(n):
    """Return the nth Fibonacci number (0-indexed)."""
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n < 0:
        raise ValueError("Input must be non-negative")
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def is_prime(n):
    """Check if a number is prime."""
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def gcd(a, b):
    """Calculate the greatest common divisor of two integers."""
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Both inputs must be integers")
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    """Calculate the least common multiple of two integers."""
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Both inputs must be integers")
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


def clamp(value, min_value, max_value):
    """Clamp a value between min and max bounds."""
    if min_value > max_value:
        raise ValueError("min_value must be <= max_value")
    return max(min_value, min(value, max_value))


def mean(numbers):
    """Calculate the arithmetic mean of a list of numbers.

    Raises:
        TypeError: If input is not a list or contains non-numeric items.
        ValueError: If the list is empty.
    """
    if not isinstance(numbers, (list, tuple)):
        raise TypeError(
            f"Expected a list or tuple, got {type(numbers).__name__}"
        )
    if not numbers:
        raise ValueError("Input list must not be empty")
    for i, item in enumerate(numbers):
        if not isinstance(item, (int, float)):
            raise TypeError(
                f"Expected numeric value at index {i}, got {type(item).__name__}"
            )
    return sum(numbers) / len(numbers)


def median(numbers):
    """Calculate the median of a list of numbers.

    Raises:
        TypeError: If input is not a list or contains non-numeric items.
        ValueError: If the list is empty.
    """
    if not isinstance(numbers, (list, tuple)):
        raise TypeError(
            f"Expected a list or tuple, got {type(numbers).__name__}"
        )
    if not numbers:
        raise ValueError("Input list must not be empty")
    for i, item in enumerate(numbers):
        if not isinstance(item, (int, float)):
            raise TypeError(
                f"Expected numeric value at index {i}, got {type(item).__name__}"
            )
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    return sorted_nums[mid]
