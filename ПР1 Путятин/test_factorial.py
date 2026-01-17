import pytest
from main import factorial


def test_factorial():
    assert factorial(1) == 1