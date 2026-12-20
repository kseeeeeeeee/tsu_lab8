"""Модуль калькулятора с базовыми арифметическими операциями."""


def add(a: float, b: float) -> float:
    """Возвращает сумму двух чисел."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Возвращает разность двух чисел."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Возвращает произведение двух чисел."""
    return a * b


def divide(a: float, b: float) -> float:
    """Возвращает частное двух чисел.

    Raises:
        ZeroDivisionError: если делитель равен нулю.
    """
    if b == 0:
        raise ZeroDivisionError("Деление на ноль невозможно")
    return a / b


def calculate(operation: str, a: float, b: float) -> float:
    """Выполняет арифметическую операцию по её символу.

    Raises:
        ValueError: если операция неизвестна.
    """
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    if operation not in operations:
        raise ValueError(f"Неизвестная операция: {operation}")

    return operations[operation](a, b)
