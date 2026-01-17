import pytest
from main import count_vowels


def test_count_vowels():
    assert count_vowels('шувалов') == 3