def is_number(value):
    try:
        float(value)
        return True
    except (TypeError, ValueError):
        return False


def is_positive(value):
    return isinstance(value, (int, float)) and value > 0


def is_non_zero(value):
    return isinstance(value, (int, float)) and value != 0


def validate_operands(a, b):
    if not is_number(a) or not is_number(b):
        raise TypeError("Operands must be numbers")
    return float(a), float(b)
