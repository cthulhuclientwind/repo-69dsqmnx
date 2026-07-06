"""Statistical functions."""

import math
from typing import List


def mean(data: List[float]) -> float:
    """Return the arithmetic mean of a list of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    if not data:
        raise ValueError("Cannot compute mean of empty list")
    return sum(data) / len(data)


def median(data: List[float]) -> float:
    """Return the median of a list of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    if not data:
        raise ValueError("Cannot compute median of empty list")
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2
    return sorted_data[mid]


def mode(data: List[float]) -> float:
    """Return the mode (most frequent value) of a list of numbers.

    If multiple values share the highest frequency, returns the smallest.

    Raises:
        ValueError: If the list is empty.
    """
    if not data:
        raise ValueError("Cannot compute mode of empty list")
    counts: dict[float, int] = {}
    for value in data:
        counts[value] = counts.get(value, 0) + 1
    max_count = max(counts.values())
    modes = [k for k, v in counts.items() if v == max_count]
    return min(modes)


def variance(data: List[float], population: bool = True) -> float:
    """Return the variance of a list of numbers.

    Args:
        data: List of numbers.
        population: If True, compute population variance; otherwise sample variance.

    Raises:
        ValueError: If the list is empty or has fewer than 2 elements
            for sample variance.
    """
    if not data:
        raise ValueError("Cannot compute variance of empty list")
    if not population and len(data) < 2:
        raise ValueError("Need at least 2 data points for sample variance")
    avg = mean(data)
    squared_diffs = [(x - avg) ** 2 for x in data]
    divisor = len(data) if population else (len(data) - 1)
    return sum(squared_diffs) / divisor


def standard_deviation(data: List[float], population: bool = True) -> float:
    """Return the standard deviation of a list of numbers.

    Args:
        data: List of numbers.
        population: If True, compute population std dev; otherwise sample std dev.

    Raises:
        ValueError: If the list is empty or has fewer than 2 elements
            for sample std dev.
    """
    return math.sqrt(variance(data, population))


def percentile(data: List[float], p: float) -> float:
    """Return the p-th percentile of a list of numbers using linear interpolation.

    Args:
        data: List of numbers.
        p: Percentile value between 0 and 100.

    Raises:
        ValueError: If the list is empty or p is out of range.
    """
    if not data:
        raise ValueError("Cannot compute percentile of empty list")
    if p < 0 or p > 100:
        raise ValueError("Percentile must be between 0 and 100")
    sorted_data = sorted(data)
    n = len(sorted_data)
    if n == 1:
        return sorted_data[0]
    rank = (p / 100) * (n - 1)
    lower = int(rank)
    upper = lower + 1
    if upper >= n:
        return sorted_data[-1]
    weight = rank - lower
    return sorted_data[lower] * (1 - weight) + sorted_data[upper] * weight


def correlation(x: List[float], y: List[float]) -> float:
    """Return the Pearson correlation coefficient between two lists.

    Raises:
        ValueError: If lists have different lengths or fewer than 2 elements.
    """
    if len(x) != len(y):
        raise ValueError("Lists must have the same length")
    if len(x) < 2:
        raise ValueError("Need at least 2 data points")
    mean_x = mean(x)
    mean_y = mean(y)
    numerator = sum((xi - mean_x) * (yi - mean_y) for xi, yi in zip(x, y))
    denom_x = math.sqrt(sum((xi - mean_x) ** 2 for xi in x))
    denom_y = math.sqrt(sum((yi - mean_y) ** 2 for yi in y))
    if denom_x == 0 or denom_y == 0:
        raise ValueError("Standard deviation is zero; correlation is undefined")
    return numerator / (denom_x * denom_y)
