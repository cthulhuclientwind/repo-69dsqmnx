"""Tests for the number_theory module."""

import pytest

from mathlib.number_theory import (
    digital_root,
    euler_totient,
    extended_gcd,
    gcd,
    is_perfect_number,
    is_prime,
    lcm,
    mod_inverse,
    prime_factors,
    sieve_of_eratosthenes,
    sum_of_divisors,
)


class TestIsPrime:
    def test_small_primes(self):
        assert is_prime(2) is True
        assert is_prime(3) is True
        assert is_prime(5) is True
        assert is_prime(7) is True

    def test_not_prime(self):
        assert is_prime(0) is False
        assert is_prime(1) is False
        assert is_prime(4) is False
        assert is_prime(9) is False

    def test_negative(self):
        assert is_prime(-5) is False

    def test_larger_prime(self):
        assert is_prime(97) is True
        assert is_prime(101) is True

    def test_even_composite(self):
        assert is_prime(6) is False

    def test_composite_divisible_by_3(self):
        assert is_prime(15) is False

    def test_larger_composite(self):
        assert is_prime(25) is False
        assert is_prime(49) is False


class TestPrimeFactors:
    def test_prime(self):
        assert prime_factors(7) == [7]

    def test_composite(self):
        assert prime_factors(12) == [2, 2, 3]
        assert prime_factors(60) == [2, 2, 3, 5]

    def test_power_of_two(self):
        assert prime_factors(8) == [2, 2, 2]

    def test_invalid_raises(self):
        with pytest.raises(ValueError, match="n must be >= 2"):
            prime_factors(1)


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4
        assert gcd(7, 13) == 1

    def test_zero(self):
        assert gcd(0, 5) == 5
        assert gcd(5, 0) == 5

    def test_negative(self):
        assert gcd(-12, 8) == 4


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12
        assert lcm(3, 5) == 15

    def test_zero(self):
        assert lcm(0, 0) == 0

    def test_negative(self):
        assert lcm(-4, 6) == 12


class TestExtendedGcd:
    def test_basic(self):
        g, x, y = extended_gcd(35, 15)
        assert g == 5
        assert 35 * x + 15 * y == g

    def test_b_zero(self):
        g, x, y = extended_gcd(10, 0)
        assert g == 10
        assert x == 1
        assert y == 0


class TestModInverse:
    def test_basic(self):
        assert mod_inverse(3, 7) == 5
        assert (3 * 5) % 7 == 1

    def test_no_inverse_raises(self):
        with pytest.raises(ValueError, match="does not exist"):
            mod_inverse(2, 4)

    def test_invalid_modulus_raises(self):
        with pytest.raises(ValueError, match="positive"):
            mod_inverse(3, 0)


class TestSieveOfEratosthenes:
    def test_small(self):
        assert sieve_of_eratosthenes(10) == [2, 3, 5, 7]

    def test_zero(self):
        assert sieve_of_eratosthenes(0) == []

    def test_one(self):
        assert sieve_of_eratosthenes(1) == []

    def test_two(self):
        assert sieve_of_eratosthenes(2) == [2]

    def test_larger_range_hits_composite_in_sieve(self):
        primes = sieve_of_eratosthenes(30)
        assert primes == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            sieve_of_eratosthenes(-1)


class TestEulerTotient:
    def test_prime(self):
        assert euler_totient(7) == 6

    def test_one(self):
        assert euler_totient(1) == 1

    def test_power_of_prime(self):
        assert euler_totient(8) == 4

    def test_composite(self):
        assert euler_totient(12) == 4

    def test_invalid_raises(self):
        with pytest.raises(ValueError, match="n must be >= 1"):
            euler_totient(0)


class TestIsPerfectNumber:
    def test_six(self):
        assert is_perfect_number(6) is True

    def test_twenty_eight(self):
        assert is_perfect_number(28) is True

    def test_not_perfect(self):
        assert is_perfect_number(10) is False

    def test_perfect_square_divisor(self):
        assert is_perfect_number(4) is False

    def test_small(self):
        assert is_perfect_number(1) is False


class TestDigitalRoot:
    def test_single_digit(self):
        assert digital_root(5) == 5

    def test_multi_digit(self):
        assert digital_root(942) == 6
        assert digital_root(493193) == 2

    def test_zero(self):
        assert digital_root(0) == 0

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            digital_root(-1)


class TestSumOfDivisors:
    def test_prime(self):
        assert sum_of_divisors(7) == 8

    def test_composite(self):
        assert sum_of_divisors(12) == 28

    def test_one(self):
        assert sum_of_divisors(1) == 1

    def test_invalid_raises(self):
        with pytest.raises(ValueError, match="n must be >= 1"):
            sum_of_divisors(0)
