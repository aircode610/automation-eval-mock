def format_result(value, decimals=2):
    return round(float(value), decimals)


def format_expression(a, op, b, result):
    return f"{a} {op} {b} = {result}"


def format_error(message):
    return f"Error: {message}"
