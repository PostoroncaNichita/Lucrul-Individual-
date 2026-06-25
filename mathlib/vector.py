import math


class Vector:
    def __init__(self, coords):
        if not isinstance(coords, list) or len(coords) == 0:
            raise ValueError("Координаты вектора должны быть непустым списком.")
        try:
            self.coords = [float(x) for x in coords]
        except Exception:
            raise ValueError("Координаты вектора должны быть числами.")

    def _check_same_dim(self, other):
        if len(self.coords) != len(other.coords):
            raise ValueError("Размерности векторов не совпадают.")

    def length(self):
        return math.sqrt(sum(x * x for x in self.coords))

    def dot(self, other):
        self._check_same_dim(other)
        return sum(a * b for a, b in zip(self.coords, other.coords))

    def angle_with(self, other):
        self._check_same_dim(other)
        l1 = self.length()
        l2 = other.length()
        if l1 == 0 or l2 == 0:
            raise ValueError("Нельзя вычислить угол с нулевым вектором.")
        cos_val = self.dot(other) / (l1 * l2)
        cos_val = max(-1.0, min(1.0, cos_val))
        return math.degrees(math.acos(cos_val))

    def is_collinear(self, other, eps=1e-9):
        self._check_same_dim(other)
        ratio = None
        for a, b in zip(self.coords, other.coords):
            if abs(b) < eps and abs(a) < eps:
                continue
            if abs(b) < eps:
                return False
            current = a / b
            if ratio is None:
                ratio = current
            elif abs(current - ratio) > eps:
                return False
        return True

    def __add__(self, other):
        self._check_same_dim(other)
        return Vector([a + b for a, b in zip(self.coords, other.coords)])

    def __sub__(self, other):
        self._check_same_dim(other)
        return Vector([a - b for a, b in zip(self.coords, other.coords)])

    def __mul__(self, scalar):
        try:
            scalar = float(scalar)
        except Exception:
            raise ValueError("Скаляр должен быть числом.")
        return Vector([scalar * x for x in self.coords])

    def __repr__(self):
        return f"Vector({self.coords})"