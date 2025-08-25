# test_your_module.py
import pytest
from your_module import safe_divide, string_analyzer

@pytest.mark.parametrize(
    "a,b,expected",
    [
        (6, 2, 3.0),        # normal case
        (5, 0, float('inf')), # divide by zero
        (-10, -2, 5.0)      # negative values
    ]
)
def test_safe_divide(a, b, expected):
    assert safe_divide(a, b) == expected


@pytest.mark.parametrize(
    "text,expected",
    [
        ("", "empty"),
        ("12345", "numeric"),
        ("hello", "alpha"),
        ("hello123", "alphanumeric"),
        ("hello@123", "mixed"),
    ]
)
def test_string_analyzer(text, expected):
    assert string_analyzer(text) == expected
