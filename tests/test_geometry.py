"""Tests for the geometry module."""

import math

import pytest

from mathlib.geometry import (
    circle_area,
    circle_circumference,
    cylinder_surface_area,
    cylinder_volume,
    distance,
    midpoint,
    rectangle_area,
    rectangle_perimeter,
    slope,
    sphere_surface_area,
    sphere_volume,
    triangle_area,
    triangle_area_heron,
)


class TestCircleArea:
    def test_unit(self):
        assert circle_area(1) == pytest.approx(math.pi)

    def test_zero(self):
        assert circle_area(0) == 0

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            circle_area(-1)


class TestCircleCircumference:
    def test_unit(self):
        assert circle_circumference(1) == pytest.approx(2 * math.pi)

    def test_zero(self):
        assert circle_circumference(0) == 0

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            circle_circumference(-1)


class TestRectangleArea:
    def test_basic(self):
        assert rectangle_area(3, 4) == 12

    def test_square(self):
        assert rectangle_area(5, 5) == 25

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            rectangle_area(-1, 4)
        with pytest.raises(ValueError, match="negative"):
            rectangle_area(3, -2)


class TestRectanglePerimeter:
    def test_basic(self):
        assert rectangle_perimeter(3, 4) == 14

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            rectangle_perimeter(-1, 4)


class TestTriangleArea:
    def test_basic(self):
        assert triangle_area(6, 4) == 12

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            triangle_area(-1, 4)


class TestTriangleAreaHeron:
    def test_equilateral(self):
        area = triangle_area_heron(3, 3, 3)
        expected = (math.sqrt(3) / 4) * 9
        assert area == pytest.approx(expected)

    def test_right_triangle(self):
        assert triangle_area_heron(3, 4, 5) == pytest.approx(6.0)

    def test_invalid_triangle_raises(self):
        with pytest.raises(ValueError, match="triangle inequality"):
            triangle_area_heron(1, 1, 10)

    def test_non_positive_raises(self):
        with pytest.raises(ValueError, match="positive"):
            triangle_area_heron(0, 3, 4)


class TestDistance:
    def test_basic(self):
        assert distance((0, 0), (3, 4)) == pytest.approx(5.0)

    def test_same_point(self):
        assert distance((1, 1), (1, 1)) == 0.0


class TestMidpoint:
    def test_basic(self):
        assert midpoint((0, 0), (4, 6)) == (2.0, 3.0)

    def test_same_point(self):
        assert midpoint((3, 3), (3, 3)) == (3.0, 3.0)


class TestSlope:
    def test_positive(self):
        assert slope((0, 0), (2, 4)) == 2.0

    def test_horizontal(self):
        assert slope((0, 3), (5, 3)) == 0.0

    def test_vertical_raises(self):
        with pytest.raises(ValueError, match="vertical"):
            slope((1, 0), (1, 5))


class TestSphereVolume:
    def test_unit(self):
        assert sphere_volume(1) == pytest.approx((4 / 3) * math.pi)

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            sphere_volume(-1)


class TestSphereSurfaceArea:
    def test_unit(self):
        assert sphere_surface_area(1) == pytest.approx(4 * math.pi)

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            sphere_surface_area(-1)


class TestCylinderVolume:
    def test_basic(self):
        assert cylinder_volume(2, 5) == pytest.approx(math.pi * 4 * 5)

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            cylinder_volume(-1, 5)


class TestCylinderSurfaceArea:
    def test_basic(self):
        assert cylinder_surface_area(2, 5) == pytest.approx(2 * math.pi * 2 * 7)

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            cylinder_surface_area(-1, 5)
