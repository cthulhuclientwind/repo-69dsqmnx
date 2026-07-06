"""Tests for the statistics module."""

import math

import pytest

from mathlib.statistics import (
    correlation,
    mean,
    median,
    mode,
    percentile,
    standard_deviation,
    variance,
)


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3]) == 2.0

    def test_single(self):
        assert mean([10]) == 10.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            mean([])


class TestMedian:
    def test_odd(self):
        assert median([1, 2, 3]) == 2

    def test_even(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_unsorted(self):
        assert median([3, 1, 2]) == 2

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            median([])


class TestMode:
    def test_single_mode(self):
        assert mode([1, 2, 2, 3]) == 2

    def test_multiple_modes_returns_smallest(self):
        assert mode([1, 1, 2, 2]) == 1

    def test_all_same(self):
        assert mode([5, 5, 5]) == 5

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            mode([])


class TestVariance:
    def test_population(self):
        assert variance([2, 4, 4, 4, 5, 5, 7, 9]) == pytest.approx(4.0)

    def test_sample(self):
        assert variance([2, 4, 4, 4, 5, 5, 7, 9], population=False) == pytest.approx(
            4.571428571428571
        )

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            variance([])

    def test_sample_single_raises(self):
        with pytest.raises(ValueError, match="at least 2"):
            variance([1], population=False)


class TestStandardDeviation:
    def test_population(self):
        assert standard_deviation([2, 4, 4, 4, 5, 5, 7, 9]) == pytest.approx(2.0)

    def test_sample(self):
        expected = math.sqrt(4.571428571428571)
        assert standard_deviation(
            [2, 4, 4, 4, 5, 5, 7, 9], population=False
        ) == pytest.approx(expected)

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            standard_deviation([])


class TestPercentile:
    def test_50th(self):
        assert percentile([1, 2, 3, 4, 5], 50) == 3.0

    def test_0th(self):
        assert percentile([1, 2, 3], 0) == 1.0

    def test_100th(self):
        assert percentile([1, 2, 3], 100) == 3.0

    def test_single_element(self):
        assert percentile([42], 50) == 42

    def test_interpolation(self):
        assert percentile([1, 2, 3, 4], 25) == pytest.approx(1.75)

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            percentile([], 50)

    def test_out_of_range_raises(self):
        with pytest.raises(ValueError, match="between 0 and 100"):
            percentile([1, 2], -1)
        with pytest.raises(ValueError, match="between 0 and 100"):
            percentile([1, 2], 101)


class TestCorrelation:
    def test_perfect_positive(self):
        assert correlation([1, 2, 3], [2, 4, 6]) == pytest.approx(1.0)

    def test_perfect_negative(self):
        assert correlation([1, 2, 3], [6, 4, 2]) == pytest.approx(-1.0)

    def test_different_lengths_raises(self):
        with pytest.raises(ValueError, match="same length"):
            correlation([1, 2], [1, 2, 3])

    def test_too_few_points_raises(self):
        with pytest.raises(ValueError, match="at least 2"):
            correlation([1], [2])

    def test_zero_std_raises(self):
        with pytest.raises(ValueError, match="zero"):
            correlation([1, 1, 1], [1, 2, 3])
