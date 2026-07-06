"""Basic arithmetic operations."""


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of two numbers."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient of two numbers.

    Raises:
        ZeroDivisionError: If b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def power(base: float, exponent: float) -> float:
    """Return base raised to the exponent."""
    return base**exponent


def modulo(a: float, b: float) -> float:
    """Return the remainder of a divided by b.

    Raises:
        ZeroDivisionError: If b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("Cannot compute modulo with zero divisor")
    return a % b


def integer_divide(a: float, b: float) -> int:
    """Return the integer quotient of a divided by b.

    Raises:
        ZeroDivisionError: If b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return int(a // b)


def negate(a: float) -> float:
    """Return the negation of a number."""
    return -a


def absolute(a: float) -> float:
    """Return the absolute value of a number."""
    if a < 0:
        return -a
    return a
