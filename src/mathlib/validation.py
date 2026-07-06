"""Shared validation utilities used across mathlib modules."""

from typing import List


def validate_non_negative(value: float, name: str = "Value") -> None:
    """Raise ValueError if value is negative."""
    if value < 0:
        raise ValueError(f"{name} cannot be negative")


def validate_positive(value: float, name: str = "Value") -> None:
    """Raise ValueError if value is not positive."""
    if value <= 0:
        raise ValueError(f"{name} must be positive")


def validate_non_negative_int(n: int, name: str = "n") -> None:
    """Raise ValueError if integer is negative."""
    if n < 0:
        raise ValueError(f"{name} must be non-negative")


def validate_non_empty(data: List[float], name: str = "data") -> None:
    """Raise ValueError if list is empty."""
    if not data:
        raise ValueError(f"Cannot compute {name} of empty list")
