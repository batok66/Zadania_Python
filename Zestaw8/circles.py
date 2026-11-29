from points import Point
import math

class Circle:
    """Klasa reprezentująca okręgi na płaszczyźnie."""

    def __init__(self, x, y, radius):
        if radius < 0:
            raise ValueError("promień ujemny")
        self.pt = Point(x, y)
        self.radius = radius

    def __repr__(self):            # "Circle(x, y, radius)"
        return "Circle({}, {}, {})".format(self.pt.x, self.pt.y, self.radius)

    def __eq__(self, other):
        return self.pt == other.pt and self.radius == other.radius

    def __ne__(self, other):
        return not self == other

    def area(self):                # pole powierzchni
        return math.pi * self.radius * self.radius

    def move(self, x, y):          # przesuniecie o (x, y)
        self.pt.x += x
        self.pt.y += y

    def cover(self, other):        # najmniejszy okrąg pokrywający oba
        d = math.sqrt((self.pt.x - other.pt.x) ** 2 + (self.pt.y - other.pt.y) ** 2) # odleglosc miedzy srodkami
        r_sum = self.radius + other.radius
        r_dif = abs(self.radius - other.radius)

        if d <= r_dif:
            if self.radius > other.radius: return Circle(self.pt.x, self.pt.y, self.radius)
            return Circle(other.pt.x, other.pt.y, other.radius)

        else:
            new_radius = (r_sum + d) / 2
            new_x = self.pt.x + (new_radius - self.radius) / d * (other.pt.x - self.pt.x)
            new_y = self.pt.y + (new_radius - self.radius) / d * (other.pt.y - self.pt.y)
            return Circle(new_x, new_y, new_radius)

    @classmethod
    def from_points(cls, points):
        try:
            p1, p2, p3 = points
        except ValueError:
            raise ValueError("Zla liczba arguemntow wywolania metody.")

        x1, y1 = p1.x, p1.y ; x2, y2 = p2.x, p2.y ; x3, y3 = p3.x, p3.y

        c1 = (x3 ** 2 + y3 ** 2) - (x1 ** 2 + y1 ** 2)
        c2 = (x2 ** 2 + y2 ** 2) - (x1 ** 2 + y1 ** 2)

        detW = 4 * ((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1))
        if detW == 0: raise ValueError("Punkty sa wspoliniowe.")

        detWx = 2 * (c1 * (y1 - y2) - c2 * (y1 - y3))
        detWy = 2 * (c2 * (x1 - x3) - c1 * (x1 - x2))

        x0 = detWx / detW
        y0 = detWy / detW

        r = math.sqrt((x3-x0) ** 2 + (y3-y0) ** 2)

        return cls(x0, y0, r)

    # skrajne punkty dla okregu
    @property
    def left(self):
        return self.pt.x - self.radius

    @property
    def right(self):
        return self.pt.x + self.radius

    @property
    def top(self):
        return self.pt.y +self.radius

    @property
    def bottom(self):
        return self.pt.y - self.radius

    @property
    def width(self):
        return 2 * self.radius

    @property
    def height(self):
        return 2 * self.radius

    # skrajne punkty dla prostokata opisanego na okregu
    @property
    def topleft(self):
        return Point(self.pt.x - self.radius, self.pt.y + self.radius)
    @property
    def topright(self):
        return Point(self.pt.x + self.radius, self.pt.y + self.radius)
    @property
    def bottomleft(self):
        return Point(self.pt.x - self.radius, self.pt.y - self.radius)
    @property
    def bottomright(self):
        return Point(self.pt.x + self.radius, self.pt.y - self.radius)
