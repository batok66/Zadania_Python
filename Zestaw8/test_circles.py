import math
import pytest

from points import Point
from circles import Circle


def test_init():
    c = Circle(1, 2, 3)
    assert c.pt == Point(1, 2)
    assert c.radius == 3
    with pytest.raises(ValueError):
        Circle(0, 0, -1)


def test_repr():
    assert repr(Circle(1, 2, 3)) == "Circle(1, 2, 3)"
    assert repr(Circle(0, 0, 0)) == "Circle(0, 0, 0)"


def test_eq():
    assert Circle(1, 2, 3) == Circle(1, 2, 3)
    assert not (Circle(1, 2, 3) == Circle(1, 2, 4))


def test_ne():
    assert Circle(1, 2, 3) != Circle(0, 2, 3)
    assert not (Circle(1, 2, 3) != Circle(1, 2, 3))


def test_area():
    assert Circle(0, 0, 1).area() == pytest.approx(math.pi)
    assert Circle(5, 5, 2).area() == pytest.approx(4 * math.pi)


def test_move():
    c = Circle(1, 2, 3)
    c.move(2, -5)
    assert c == Circle(3, -3, 3)
    c.move(0, 0)
    assert c == Circle(3, -3, 3)


def test_cover():
    # nachodzace na siebie
    c = Circle(0, 0, 3).cover(Circle(6, 0, 5))
    assert c.pt.x == pytest.approx(4)
    assert c.pt.y == pytest.approx(0)
    assert c.radius == pytest.approx(7)

    # rozlaczne
    c = Circle(0, 0, 1).cover(Circle(10, 0, 2))
    assert c.pt.x == pytest.approx(5.5)
    assert c.pt.y == pytest.approx(0)
    assert c.radius == pytest.approx(6.5)

    # pokrywajace sie
    assert Circle(0, 0, 5).cover(Circle(1, 0, 2)) == Circle(0, 0, 5)
    assert Circle(1, 0, 2).cover(Circle(0, 0, 5)) == Circle(0, 0, 5)


def test_from_points():
    c = Circle.from_points((Point(0, 0), Point(4, 0), Point(0, 3)))
    assert c.pt.x == pytest.approx(2)
    assert c.pt.y == pytest.approx(1.5)
    assert c.radius == pytest.approx(2.5)

def test_properties():
    c = Circle(1, 2, 3)
    assert c.left == -2
    assert c.right == 4
    assert c.bottom == -1
    assert c.top == 5
    assert c.width == 6
    assert c.height == 6
    assert c.topleft == Point(-2, 5)
    assert c.bottomleft == Point(-2, -1)
    assert c.topright == Point(4, 5)
    assert c.bottomright == Point(4, -1)