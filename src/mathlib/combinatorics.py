"""Combinatorics functions."""

from typing import List

MAX_FACTORIAL_N = 1000
MAX_FIBONACCI_N = 10000


def factorial(n: int) -> int:
    """Return the factorial of n.

    Raises:
        ValueError: If n is negative or exceeds MAX_FACTORIAL_N.
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n > MAX_FACTORIAL_N:
        raise ValueError(
            f"Input too large (n={n}); maximum allowed is {MAX_FACTORIAL_N} "
            f"to prevent resource exhaustion"
        )
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def permutations(n: int, r: int) -> int:
    """Return the number of r-permutations of n items (nPr).

    Raises:
        ValueError: If n or r is negative, or r > n.
    """
    if n < 0 or r < 0:
        raise ValueError("n and r must be non-negative")
    if r > n:
        raise ValueError("r cannot be greater than n")
    return factorial(n) // factorial(n - r)


def combinations(n: int, r: int) -> int:
    """Return the number of r-combinations of n items (nCr).

    Raises:
        ValueError: If n or r is negative, or r > n.
    """
    if n < 0 or r < 0:
        raise ValueError("n and r must be non-negative")
    if r > n:
        raise ValueError("r cannot be greater than n")
    return factorial(n) // (factorial(r) * factorial(n - r))


def fibonacci(n: int) -> int:
    """Return the n-th Fibonacci number (0-indexed).

    fib(0)=0, fib(1)=1, fib(2)=1, ...

    Raises:
        ValueError: If n is negative or exceeds MAX_FIBONACCI_N.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n > MAX_FIBONACCI_N:
        raise ValueError(
            f"Input too large (n={n}); maximum allowed is {MAX_FIBONACCI_N} "
            f"to prevent resource exhaustion"
        )
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def catalan(n: int) -> int:
    """Return the n-th Catalan number.

    Raises:
        ValueError: If n is negative.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    return combinations(2 * n, n) // (n + 1)


def pascal_triangle_row(n: int) -> List[int]:
    """Return the n-th row (0-indexed) of Pascal's triangle.

    Raises:
        ValueError: If n is negative.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    return [combinations(n, k) for k in range(n + 1)]


def binomial_coefficient(n: int, k: int) -> int:
    """Return the binomial coefficient C(n, k).

    This is an alias for combinations(n, k).

    Raises:
        ValueError: If n or k is negative, or k > n.
    """
    return combinations(n, k)


def derangements(n: int) -> int:
    """Return the number of derangements of n items.

    A derangement is a permutation where no element appears in its original position.

    Raises:
        ValueError: If n is negative.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 1
    if n == 1:
        return 0
    a, b = 1, 0
    for i in range(2, n + 1):
        a, b = b, (i - 1) * (a + b)
    return b


def stirling_second(n: int, k: int) -> int:
    """Return the Stirling number of the second kind S(n, k).

    S(n, k) counts the number of ways to partition n elements into k non-empty subsets.

    Raises:
        ValueError: If n or k is negative.
    """
    if n < 0 or k < 0:
        raise ValueError("n and k must be non-negative")
    if k == 0:
        return 1 if n == 0 else 0
    if k > n:
        return 0
    if k == 1 or k == n:
        return 1
    result = 0
    for i in range(k + 1):
        sign = (-1) ** (k - i)
        result += sign * combinations(k, i) * (i**n)
    return result // factorial(k)
