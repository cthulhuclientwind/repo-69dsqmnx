"""Number theory functions."""

import math
from typing import List, Tuple

MAX_SIEVE_LIMIT = 10_000_000


def is_prime(n: int) -> bool:
    """Check if a number is prime.

    Args:
        n: Integer to check.

    Returns:
        True if n is prime, False otherwise.
    """
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def prime_factors(n: int) -> List[int]:
    """Return the list of prime factors of n (with repetition).

    Raises:
        ValueError: If n < 2.
    """
    if n < 2:
        raise ValueError("n must be >= 2")
    factors: List[int] = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of a and b."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """Return the least common multiple of a and b."""
    if a == 0 and b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


def extended_gcd(a: int, b: int) -> Tuple[int, int, int]:
    """Return (gcd, x, y) such that a*x + b*y = gcd(a, b).

    Uses an iterative implementation to avoid stack overflow on large inputs.
    """
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    return old_r, old_s, old_t


def mod_inverse(a: int, m: int) -> int:
    """Return the modular multiplicative inverse of a modulo m.

    Raises:
        ValueError: If the inverse does not exist or m <= 0.
    """
    if m <= 0:
        raise ValueError("Modulus must be positive")
    g, x, _ = extended_gcd(a % m, m)
    if g != 1:
        raise ValueError(f"Modular inverse does not exist for a={a}, m={m}")
    return x % m


def sieve_of_eratosthenes(limit: int) -> List[int]:
    """Return all primes up to and including limit.

    Raises:
        ValueError: If limit < 0 or exceeds MAX_SIEVE_LIMIT.
    """
    if limit < 0:
        raise ValueError("Limit must be non-negative")
    if limit > MAX_SIEVE_LIMIT:
        raise ValueError(
            f"Limit too large ({limit}); maximum allowed is {MAX_SIEVE_LIMIT} "
            f"to prevent excessive memory allocation"
        )
    if limit < 2:
        return []
    is_p = [True] * (limit + 1)
    is_p[0] = is_p[1] = False
    for i in range(2, int(math.isqrt(limit)) + 1):
        if is_p[i]:
            for j in range(i * i, limit + 1, i):
                is_p[j] = False
    return [i for i, v in enumerate(is_p) if v]


def euler_totient(n: int) -> int:
    """Return Euler's totient function phi(n).

    Raises:
        ValueError: If n < 1.
    """
    if n < 1:
        raise ValueError("n must be >= 1")
    result = n
    p = 2
    temp = n
    while p * p <= temp:
        if temp % p == 0:
            while temp % p == 0:
                temp //= p
            result -= result // p
        p += 1
    if temp > 1:
        result -= result // temp
    return result


def is_perfect_number(n: int) -> bool:
    """Check if n is a perfect number (sum of proper divisors equals n).

    Returns False for n < 2.
    """
    if n < 2:
        return False
    divisor_sum = 1
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0:
            divisor_sum += i
            if i != n // i:
                divisor_sum += n // i
    return divisor_sum == n


def digital_root(n: int) -> int:
    """Return the digital root of a non-negative integer.

    The digital root is obtained by repeatedly summing digits
    until a single digit remains.

    Raises:
        ValueError: If n is negative.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 0
    return 1 + (n - 1) % 9


def sum_of_divisors(n: int) -> int:
    """Return the sum of all divisors of n (including n itself).

    Raises:
        ValueError: If n < 1.
    """
    if n < 1:
        raise ValueError("n must be >= 1")
    total = 0
    for i in range(1, int(math.isqrt(n)) + 1):
        if n % i == 0:
            total += i
            if i != n // i:
                total += n // i
    return total
