import pytest
from main import add


def test_sum():
    assert add(2, 3) == 5