import pytest
from src.validator import is_number, is_positive, is_non_zero, validate_operands


def test_is_number():
    assert is_number(42) is True
    assert is_number(3.14) is True
    assert is_number("7") is True
    assert is_number("abc") is False
    assert is_number(None) is False


def test_is_positive():
    assert is_positive(1) is True
    assert is_positive(0.001) is True
    assert is_positive(0) is False
    assert is_positive(-5) is False


def test_is_non_zero():
    assert is_non_zero(1) is True
    assert is_non_zero(-1) is True
    assert is_non_zero(0) is False


def test_validate_operands():
    a, b = validate_operands(3, 4)
    assert a == 3.0 and b == 4.0


def test_validate_operands_invalid():
    with pytest.raises(TypeError, match="Operands must be numbers"):
        validate_operands("x", 2)
