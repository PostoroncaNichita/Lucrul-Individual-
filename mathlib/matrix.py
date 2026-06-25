from copy import deepcopy

from mathlib.vector import Vector


class Matrix:
    def __init__(self, data):
        if not isinstance(data, list) or len(data) == 0:
            raise ValueError("Матрица должна быть непустым двумерным списком.")
        if not all(isinstance(row, list) and len(row) > 0 for row in data):
            raise ValueError("Каждая строка матрицы должна быть непустым списком.")
        row_len = len(data[0])
        if any(len(row) != row_len for row in data):
            raise ValueError("Все строки матрицы должны быть одинаковой длины.")
        try:
            self.data = [[float(x) for x in row] for row in data]
        except Exception:
            raise ValueError("Элементы матрицы должны быть числами.")

    @property
    def shape(self):
        return len(self.data), len(self.data[0])

    def _check_same_shape(self, other):
        if self.shape != other.shape:
            raise ValueError("Размеры матриц не совпадают.")

    def _is_square(self):
        r, c = self.shape
        return r == c

    def __add__(self, other):
        self._check_same_shape(other)
        return Matrix(
            [[a + b for a, b in zip(r1, r2)] for r1, r2 in zip(self.data, other.data)]
        )

    def __sub__(self, other):
        self._check_same_shape(other)
        return Matrix(
            [[a - b for a, b in zip(r1, r2)] for r1, r2 in zip(self.data, other.data)]
        )

    def __mul__(self, other):
        r1, c1 = self.shape
        r2, c2 = other.shape
        if c1 != r2:
            raise ValueError("Для умножения матриц число столбцов A должно равняться числу строк B.")
        result = [[0.0 for _ in range(c2)] for _ in range(r1)]
        for i in range(r1):
            for j in range(c2):
                result[i][j] = sum(self.data[i][k] * other.data[k][j] for k in range(c1))
        return Matrix(result)

    def multiply_vector(self, vector):
        rows, cols = self.shape
        if len(vector.coords) != cols:
            raise ValueError("Размерность вектора не соответствует числу столбцов матрицы.")
        res = [sum(self.data[i][j] * vector.coords[j] for j in range(cols)) for i in range(rows)]
        return Vector(res)

    def transpose(self):
        rows, cols = self.shape
        return Matrix([[self.data[i][j] for i in range(rows)] for j in range(cols)])

    def determinant(self):
        if not self._is_square():
            raise ValueError("Определитель существует только для квадратной матрицы.")
        n, _ = self.shape
        mat = deepcopy(self.data)
        det = 1.0

        for i in range(n):
            pivot = i
            for j in range(i + 1, n):
                if abs(mat[j][i]) > abs(mat[pivot][i]):
                    pivot = j

            if abs(mat[pivot][i]) < 1e-12:
                return 0.0

            if pivot != i:
                mat[i], mat[pivot] = mat[pivot], mat[i]
                det *= -1

            det *= mat[i][i]

            for j in range(i + 1, n):
                factor = mat[j][i] / mat[i][i]
                for k in range(i, n):
                    mat[j][k] -= factor * mat[i][k]

        return det

    def solve_gauss(self, b):
        if not self._is_square():
            raise ValueError("Метод Гаусса применим только к квадратной матрице.")
        n, _ = self.shape
        if not isinstance(b, list) or len(b) != n:
            raise ValueError("Вектор правых частей b должен быть списком длины n.")
        try:
            b = [float(x) for x in b]
        except Exception:
            raise ValueError("Элементы вектора b должны быть числами.")

        aug = [self.data[i] + [b[i]] for i in range(n)]

        for i in range(n):
            pivot = i
            for j in range(i + 1, n):
                if abs(aug[j][i]) > abs(aug[pivot][i]):
                    pivot = j

            if abs(aug[pivot][i]) < 1e-12:
                raise ValueError("Система не имеет единственного решения (матрица вырожденная).")

            aug[i], aug[pivot] = aug[pivot], aug[i]

            pivot_val = aug[i][i]
            for k in range(i, n + 1):
                aug[i][k] /= pivot_val

            for j in range(i + 1, n):
                factor = aug[j][i]
                for k in range(i, n + 1):
                    aug[j][k] -= factor * aug[i][k]

        x = [0.0] * n
        for i in range(n - 1, -1, -1):
            x[i] = aug[i][n] - sum(aug[i][j] * x[j] for j in range(i + 1, n))

        return x

    def __repr__(self):
        return f"Matrix({self.data})"