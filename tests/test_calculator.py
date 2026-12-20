import pytest

from tsu_lab8.calculator import add, subtract, multiply, divide, calculate


def test_add():
    assert add(10, 5) == 15


def test_subtract():
    assert subtract(10, 5) == 5


def test_multiply():
    assert multiply(10, 5) == 50


def test_divide():
    assert divide(10, 5) == 2


def test_divide_fraction():
    assert divide(7, 2) == 3.5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)


@pytest.mark.parametrize(
    ("operation", "expected"),
    [
        ("+", 15),
        ("-", 5),
        ("*", 50),
        ("/", 2),
    ],
)
def test_calculate(operation, expected):
    assert calculate(operation, 10, 5) == expected


def test_calculate_unknown_operation():
    with pytest.raises(ValueError):
        calculate("%", 10, 5)
