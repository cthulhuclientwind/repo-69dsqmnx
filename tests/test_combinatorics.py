"""Tests for the combinatorics module."""

import pytest

from mathlib.combinatorics import (
    binomial_coefficient,
    catalan,
    combinations,
    derangements,
    factorial,
    fibonacci,
    pascal_triangle_row,
    permutations,
    stirling_second,
)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_small_values(self):
        assert factorial(5) == 120
        assert factorial(3) == 6
        assert factorial(10) == 3628800

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            factorial(-1)


class TestPermutations:
    def test_basic(self):
        assert permutations(5, 2) == 20
        assert permutations(5, 5) == 120

    def test_r_zero(self):
        assert permutations(5, 0) == 1

    def test_n_equals_r(self):
        assert permutations(4, 4) == 24

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            permutations(-1, 2)
        with pytest.raises(ValueError, match="non-negative"):
            permutations(5, -1)

    def test_r_greater_than_n_raises(self):
        with pytest.raises(ValueError, match="r cannot be greater"):
            permutations(3, 5)


class TestCombinations:
    def test_basic(self):
        assert combinations(5, 2) == 10
        assert combinations(10, 3) == 120

    def test_r_zero(self):
        assert combinations(5, 0) == 1

    def test_r_equals_n(self):
        assert combinations(5, 5) == 1

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            combinations(-1, 2)
        with pytest.raises(ValueError, match="non-negative"):
            combinations(5, -1)

    def test_r_greater_than_n_raises(self):
        with pytest.raises(ValueError, match="r cannot be greater"):
            combinations(3, 5)


class TestFibonacci:
    def test_base_cases(self):
        assert fibonacci(0) == 0
        assert fibonacci(1) == 1

    def test_sequence(self):
        assert fibonacci(2) == 1
        assert fibonacci(5) == 5
        assert fibonacci(10) == 55

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            fibonacci(-1)


class TestCatalan:
    def test_small_values(self):
        assert catalan(0) == 1
        assert catalan(1) == 1
        assert catalan(2) == 2
        assert catalan(3) == 5
        assert catalan(4) == 14

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            catalan(-1)


class TestPascalTriangleRow:
    def test_row_zero(self):
        assert pascal_triangle_row(0) == [1]

    def test_row_one(self):
        assert pascal_triangle_row(1) == [1, 1]

    def test_row_four(self):
        assert pascal_triangle_row(4) == [1, 4, 6, 4, 1]

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            pascal_triangle_row(-1)


class TestBinomialCoefficient:
    def test_same_as_combinations(self):
        assert binomial_coefficient(5, 2) == combinations(5, 2)
        assert binomial_coefficient(10, 0) == 1


class TestDerangements:
    def test_base_cases(self):
        assert derangements(0) == 1
        assert derangements(1) == 0

    def test_small_values(self):
        assert derangements(2) == 1
        assert derangements(3) == 2
        assert derangements(4) == 9
        assert derangements(5) == 44

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            derangements(-1)


class TestStirlingSecond:
    def test_base_cases(self):
        assert stirling_second(0, 0) == 1
        assert stirling_second(1, 0) == 0

    def test_k_equals_one(self):
        assert stirling_second(5, 1) == 1

    def test_k_equals_n(self):
        assert stirling_second(5, 5) == 1

    def test_k_greater_than_n(self):
        assert stirling_second(3, 5) == 0

    def test_known_values(self):
        assert stirling_second(4, 2) == 7
        assert stirling_second(5, 3) == 25

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            stirling_second(-1, 2)
        with pytest.raises(ValueError, match="non-negative"):
            stirling_second(3, -1)
