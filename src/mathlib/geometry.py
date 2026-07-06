"""Geometry utility functions."""

import math
from typing import Tuple


def circle_area(radius: float) -> float:
    """Return the area of a circle.

    Raises:
        ValueError: If radius is negative.
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return math.pi * radius**2


def circle_circumference(radius: float) -> float:
    """Return the circumference of a circle.

    Raises:
        ValueError: If radius is negative.
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return 2 * math.pi * radius


def rectangle_area(width: float, height: float) -> float:
    """Return the area of a rectangle.

    Raises:
        ValueError: If width or height is negative.
    """
    if width < 0 or height < 0:
        raise ValueError("Dimensions cannot be negative")
    return width * height


def rectangle_perimeter(width: float, height: float) -> float:
    """Return the perimeter of a rectangle.

    Raises:
        ValueError: If width or height is negative.
    """
    if width < 0 or height < 0:
        raise ValueError("Dimensions cannot be negative")
    return 2 * (width + height)


def triangle_area(base: float, height: float) -> float:
    """Return the area of a triangle.

    Raises:
        ValueError: If base or height is negative.
    """
    if base < 0 or height < 0:
        raise ValueError("Dimensions cannot be negative")
    return 0.5 * base * height


def triangle_area_heron(a: float, b: float, c: float) -> float:
    """Return the area of a triangle using Heron's formula.

    Args:
        a, b, c: Side lengths of the triangle.

    Raises:
        ValueError: If sides cannot form a valid triangle or any side is non-positive.
    """
    if a <= 0 or b <= 0 or c <= 0:
        raise ValueError("Side lengths must be positive")
    if a + b <= c or a + c <= b or b + c <= a:
        raise ValueError("Invalid triangle: sides do not satisfy triangle inequality")
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))


def distance(p1: Tuple[float, float], p2: Tuple[float, float]) -> float:
    """Return the Euclidean distance between two 2D points."""
    return math.sqrt((p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2)


def midpoint(p1: Tuple[float, float], p2: Tuple[float, float]) -> Tuple[float, float]:
    """Return the midpoint between two 2D points."""
    return ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)


def slope(p1: Tuple[float, float], p2: Tuple[float, float]) -> float:
    """Return the slope of the line between two 2D points.

    Raises:
        ValueError: If the line is vertical (undefined slope).
    """
    if p2[0] == p1[0]:
        raise ValueError("Slope is undefined for vertical lines")
    return (p2[1] - p1[1]) / (p2[0] - p1[0])


def sphere_volume(radius: float) -> float:
    """Return the volume of a sphere.

    Raises:
        ValueError: If radius is negative.
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return (4 / 3) * math.pi * radius**3


def sphere_surface_area(radius: float) -> float:
    """Return the surface area of a sphere.

    Raises:
        ValueError: If radius is negative.
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return 4 * math.pi * radius**2


def cylinder_volume(radius: float, height: float) -> float:
    """Return the volume of a cylinder.

    Raises:
        ValueError: If radius or height is negative.
    """
    if radius < 0 or height < 0:
        raise ValueError("Dimensions cannot be negative")
    return math.pi * radius**2 * height


def cylinder_surface_area(radius: float, height: float) -> float:
    """Return the surface area of a cylinder.

    Raises:
        ValueError: If radius or height is negative.
    """
    if radius < 0 or height < 0:
        raise ValueError("Dimensions cannot be negative")
    return 2 * math.pi * radius * (radius + height)
