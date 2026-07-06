"""Matrix operations."""

from typing import List

Matrix = List[List[float]]

MAX_DETERMINANT_SIZE = 12


def _validate_matrix(matrix: Matrix, name: str = "Matrix") -> None:
    """Validate that a matrix is non-empty and rectangular.

    Raises:
        ValueError: If the matrix is empty or its rows have differing lengths.
    """
    if not matrix:
        raise ValueError(f"{name} cannot be empty")
    cols = len(matrix[0])
    if any(len(row) != cols for row in matrix):
        raise ValueError(
            f"{name} must be rectangular (all rows must have the same length)"
        )


def create_zero_matrix(rows: int, cols: int) -> Matrix:
    """Create a matrix filled with zeros.

    Raises:
        ValueError: If rows or cols is not positive.
    """
    if rows <= 0 or cols <= 0:
        raise ValueError("Dimensions must be positive")
    return [[0.0] * cols for _ in range(rows)]


def create_identity_matrix(n: int) -> Matrix:
    """Create an n x n identity matrix.

    Raises:
        ValueError: If n is not positive.
    """
    if n <= 0:
        raise ValueError("Dimension must be positive")
    matrix = create_zero_matrix(n, n)
    for i in range(n):
        matrix[i][i] = 1.0
    return matrix


def matrix_add(a: Matrix, b: Matrix) -> Matrix:
    """Add two matrices element-wise.

    Raises:
        ValueError: If matrices have incompatible dimensions.
    """
    _validate_matrix(a, "Matrix a")
    _validate_matrix(b, "Matrix b")
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        raise ValueError("Matrices must have the same dimensions")
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def matrix_subtract(a: Matrix, b: Matrix) -> Matrix:
    """Subtract matrix b from matrix a element-wise.

    Raises:
        ValueError: If matrices have incompatible dimensions.
    """
    _validate_matrix(a, "Matrix a")
    _validate_matrix(b, "Matrix b")
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        raise ValueError("Matrices must have the same dimensions")
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def matrix_multiply(a: Matrix, b: Matrix) -> Matrix:
    """Multiply two matrices.

    Raises:
        ValueError: If matrices have incompatible dimensions for multiplication.
    """
    _validate_matrix(a, "Matrix a")
    _validate_matrix(b, "Matrix b")
    if len(a[0]) != len(b):
        raise ValueError(
            "Number of columns in first matrix must equal number of rows in second"
        )
    rows_a, cols_a, cols_b = len(a), len(a[0]), len(b[0])
    result = create_zero_matrix(rows_a, cols_b)
    for i in range(rows_a):
        for j in range(cols_b):
            for k in range(cols_a):
                result[i][j] += a[i][k] * b[k][j]
    return result


def scalar_multiply(matrix: Matrix, scalar: float) -> Matrix:
    """Multiply a matrix by a scalar.

    Raises:
        ValueError: If matrix is empty or not rectangular.
    """
    _validate_matrix(matrix)
    return [
        [matrix[i][j] * scalar for j in range(len(matrix[0]))]
        for i in range(len(matrix))
    ]


def transpose(matrix: Matrix) -> Matrix:
    """Return the transpose of a matrix.

    Raises:
        ValueError: If matrix is empty or not rectangular.
    """
    _validate_matrix(matrix)
    rows, cols = len(matrix), len(matrix[0])
    return [[matrix[i][j] for i in range(rows)] for j in range(cols)]


def determinant(matrix: Matrix) -> float:
    """Compute the determinant of a square matrix.

    Uses cofactor expansion which is O(n!). For safety, matrix size is
    limited to MAX_DETERMINANT_SIZE to prevent resource exhaustion.

    Raises:
        ValueError: If matrix is not square, is empty, or exceeds size limit.
    """
    if not matrix:
        raise ValueError("Matrix cannot be empty")
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        raise ValueError("Matrix must be square")
    if n > MAX_DETERMINANT_SIZE:
        raise ValueError(
            f"Matrix too large ({n}x{n}); maximum allowed is "
            f"{MAX_DETERMINANT_SIZE}x{MAX_DETERMINANT_SIZE} "
            f"to prevent resource exhaustion (O(n!) algorithm)"
        )
    if n == 1:
        return matrix[0][0]
    if n == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    det = 0.0
    for j in range(n):
        minor = [[matrix[i][k] for k in range(n) if k != j] for i in range(1, n)]
        cofactor = ((-1) ** j) * matrix[0][j] * determinant(minor)
        det += cofactor
    return det


def trace(matrix: Matrix) -> float:
    """Return the trace (sum of diagonal elements) of a square matrix.

    Raises:
        ValueError: If matrix is not square or is empty.
    """
    if not matrix:
        raise ValueError("Matrix cannot be empty")
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        raise ValueError("Matrix must be square")
    return sum(matrix[i][i] for i in range(n))


def matrix_power(matrix: Matrix, n: int) -> Matrix:
    """Raise a square matrix to the n-th power.

    Raises:
        ValueError: If matrix is not square, is empty, or n is negative.
    """
    if not matrix:
        raise ValueError("Matrix cannot be empty")
    size = len(matrix)
    if any(len(row) != size for row in matrix):
        raise ValueError("Matrix must be square")
    if n < 0:
        raise ValueError("Exponent must be non-negative")
    if n == 0:
        return create_identity_matrix(size)
    result = matrix
    for _ in range(n - 1):
        result = matrix_multiply(result, matrix)
    return result
