import pytest
from main import greet


def test_dreet():
    assert greet('Кирилл') == 'Привет, Кирилл!'