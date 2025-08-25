# your_module.py

def safe_divide(a: float, b: float) -> float:
    """Divides a by b. Returns 'inf' if dividing by zero."""
    try:
        return a / b
    except ZeroDivisionError:
        return float('inf')


def string_analyzer(text: str) -> str:
    """
    Analyzes string input and returns category.
    - Empty → 'empty'
    - Digits only → 'numeric'
    - Alphabet only → 'alpha'
    - Alphanumeric → 'alphanumeric'
    - Otherwise → 'mixed'
    """
    if not text:
        return "empty"
    elif text.isdigit():
        return "numeric"
    elif text.isalpha():
        return "alpha"
    elif text.isalnum():
        return "alphanumeric"
    else:
        return "mixed"
