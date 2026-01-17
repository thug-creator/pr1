import pytest
from main import find_max


def test_find_max():
    assert find_max([1, 5, 9, 10]) == 10
