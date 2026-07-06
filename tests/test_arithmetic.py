"""Tests for the arithmetic module - well covered."""

import pytest

from mathlib.arithmetic import (
    absolute,
    add,
    divide,
    integer_divide,
    modulo,
    multiply,
    negate,
    power,
    subtract,
)


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 0) == 0
    assert subtract(-1, -1) == 0


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(0, 5) == 0
    assert multiply(-2, 3) == -6


def test_divide():
    assert divide(10, 2) == 5.0
    assert divide(7, 2) == 3.5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)


def test_power():
    assert power(2, 3) == 8
    assert power(5, 0) == 1


def test_modulo():
    assert modulo(10, 3) == 1
    assert modulo(7, 2) == 1


def test_modulo_by_zero():
    with pytest.raises(ZeroDivisionError):
        modulo(5, 0)


def test_integer_divide():
    assert integer_divide(10, 3) == 3
    assert integer_divide(7, 2) == 3


def test_integer_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        integer_divide(5, 0)


def test_negate():
    assert negate(5) == -5
    assert negate(-3) == 3
    assert negate(0) == 0


def test_absolute():
    assert absolute(5) == 5
    assert absolute(-3) == 3
    assert absolute(0) == 0
