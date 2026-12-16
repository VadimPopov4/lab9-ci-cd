import pytest
from calculator import Calculator


@pytest.mark.parametrize('a, b, expected', [
    (2, 3, 5),
    (-4, 7, 3),
    (0, 0, 0),
    (2.5, 1.5, 4),
])
def test_add(a, b, expected):
    assert Calculator().add(a, b) == expected


@pytest.mark.parametrize('a, b, expected', [
    (10, 2, 5),
    (-12, 3, -4),
    (0, 5, 0),
    (5, 2, 2.5),
])
def test_divide(a, b, expected):
    assert Calculator().divide(a, b) == expected


@pytest.mark.parametrize('n, expected', [
    (2, True),
    (7, True),
    (9, False),
    (4, False),
    (1, False),
    (0, False),
    (-5, False),
])
def test_is_prime_number(n, expected):
    assert Calculator().is_prime_number(n) == expected


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError, match='Деление на ноль'):
        Calculator().divide(10, 0)
