from src.formatter import format_result, format_expression, format_error


def test_format_result():
    assert format_result(3.14159) == 3.14
    assert format_result(3.14159, decimals=4) == 3.1416
    assert format_result(5) == 5.0


def test_format_expression():
    assert format_expression(2, "+", 3, 5) == "2 + 3 = 5"
    assert format_expression(10, "/", 2, 5.0) == "10 / 2 = 5.0"


def test_format_error():
    assert format_error("Cannot divide by zero") == "Error: Cannot divide by zero"
