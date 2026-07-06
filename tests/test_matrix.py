"""Tests for the matrix module."""

import pytest

from mathlib.matrix import (
    create_identity_matrix,
    create_zero_matrix,
    determinant,
    matrix_add,
    matrix_multiply,
    matrix_power,
    matrix_subtract,
    scalar_multiply,
    trace,
    transpose,
)


class TestCreateZeroMatrix:
    def test_basic(self):
        m = create_zero_matrix(2, 3)
        assert m == [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]

    def test_square(self):
        m = create_zero_matrix(2, 2)
        assert len(m) == 2
        assert all(len(row) == 2 for row in m)

    def test_invalid_dimensions(self):
        with pytest.raises(ValueError, match="positive"):
            create_zero_matrix(0, 3)
        with pytest.raises(ValueError, match="positive"):
            create_zero_matrix(2, -1)


class TestCreateIdentityMatrix:
    def test_basic(self):
        m = create_identity_matrix(3)
        assert m == [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]]

    def test_one(self):
        assert create_identity_matrix(1) == [[1.0]]

    def test_invalid(self):
        with pytest.raises(ValueError, match="positive"):
            create_identity_matrix(0)


class TestMatrixAdd:
    def test_basic(self):
        a = [[1, 2], [3, 4]]
        b = [[5, 6], [7, 8]]
        assert matrix_add(a, b) == [[6, 8], [10, 12]]

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            matrix_add([], [[1]])

    def test_incompatible_raises(self):
        with pytest.raises(ValueError, match="same dimensions"):
            matrix_add([[1, 2]], [[1, 2], [3, 4]])

    def test_jagged_raises(self):
        with pytest.raises(ValueError, match="rectangular"):
            matrix_add([[1, 2], [3]], [[1, 2], [3, 4]])


class TestMatrixSubtract:
    def test_basic(self):
        a = [[5, 6], [7, 8]]
        b = [[1, 2], [3, 4]]
        assert matrix_subtract(a, b) == [[4, 4], [4, 4]]

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            matrix_subtract([], [[1]])

    def test_incompatible_raises(self):
        with pytest.raises(ValueError, match="same dimensions"):
            matrix_subtract([[1, 2]], [[1, 2], [3, 4]])

    def test_jagged_raises(self):
        with pytest.raises(ValueError, match="rectangular"):
            matrix_subtract([[1, 2], [3]], [[1, 2], [3, 4]])


class TestMatrixMultiply:
    def test_basic(self):
        a = [[1, 2], [3, 4]]
        b = [[5, 6], [7, 8]]
        assert matrix_multiply(a, b) == [[19, 22], [43, 50]]

    def test_non_square(self):
        a = [[1, 2, 3]]
        b = [[4], [5], [6]]
        assert matrix_multiply(a, b) == [[32]]

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            matrix_multiply([], [[1]])

    def test_incompatible_raises(self):
        with pytest.raises(ValueError, match="columns"):
            matrix_multiply([[1, 2]], [[1, 2]])

    def test_jagged_raises(self):
        with pytest.raises(ValueError, match="rectangular"):
            matrix_multiply([[1, 2], [3]], [[1], [2]])


class TestScalarMultiply:
    def test_basic(self):
        m = [[1, 2], [3, 4]]
        assert scalar_multiply(m, 2) == [[2, 4], [6, 8]]

    def test_zero(self):
        m = [[1, 2], [3, 4]]
        assert scalar_multiply(m, 0) == [[0, 0], [0, 0]]

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            scalar_multiply([], 2)

    def test_jagged_raises(self):
        with pytest.raises(ValueError, match="rectangular"):
            scalar_multiply([[1, 2], [3]], 2)


class TestTranspose:
    def test_square(self):
        m = [[1, 2], [3, 4]]
        assert transpose(m) == [[1, 3], [2, 4]]

    def test_non_square(self):
        m = [[1, 2, 3], [4, 5, 6]]
        assert transpose(m) == [[1, 4], [2, 5], [3, 6]]

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            transpose([])

    def test_jagged_raises(self):
        with pytest.raises(ValueError, match="rectangular"):
            transpose([[1, 2], [3]])


class TestDeterminant:
    def test_1x1(self):
        assert determinant([[5]]) == 5

    def test_2x2(self):
        assert determinant([[1, 2], [3, 4]]) == pytest.approx(-2)

    def test_3x3(self):
        m = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
        assert determinant(m) == pytest.approx(27)

    def test_identity(self):
        assert determinant(create_identity_matrix(3)) == pytest.approx(1)

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            determinant([])

    def test_non_square_raises(self):
        with pytest.raises(ValueError, match="square"):
            determinant([[1, 2, 3], [4, 5, 6]])


class TestTrace:
    def test_basic(self):
        m = [[1, 2], [3, 4]]
        assert trace(m) == 5

    def test_identity(self):
        assert trace(create_identity_matrix(4)) == 4

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            trace([])

    def test_non_square_raises(self):
        with pytest.raises(ValueError, match="square"):
            trace([[1, 2, 3], [4, 5, 6]])


class TestMatrixPower:
    def test_power_zero(self):
        m = [[1, 2], [3, 4]]
        assert matrix_power(m, 0) == create_identity_matrix(2)

    def test_power_one(self):
        m = [[1, 2], [3, 4]]
        assert matrix_power(m, 1) == m

    def test_power_two(self):
        m = [[1, 2], [3, 4]]
        expected = matrix_multiply(m, m)
        assert matrix_power(m, 2) == expected

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            matrix_power([], 2)

    def test_non_square_raises(self):
        with pytest.raises(ValueError, match="square"):
            matrix_power([[1, 2, 3], [4, 5, 6]], 2)

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            matrix_power([[1, 2], [3, 4]], -1)
