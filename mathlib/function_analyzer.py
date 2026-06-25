class FunctionAnalyzer:
    """
    f(x) = a*x^2 + b*x + c
    """

    def __init__(self, coeffs):
        try:
            self.a = float(coeffs.get("a", 0))
            self.b = float(coeffs.get("b", 0))
            self.c = float(coeffs.get("c", 0))
        except Exception:
            raise ValueError("Коэффициенты функции должны быть числами.")

    def f(self, x):
        return self.a * x * x + self.b * x + self.c

    def find_min_max(self, left, right, step=0.1):
        if step <= 0:
            raise ValueError("Шаг должен быть положительным.")
        if left >= right:
            raise ValueError("Левая граница должна быть меньше правой.")

        x = left
        min_x, max_x = left, left
        min_y, max_y = self.f(left), self.f(left)

        while x <= right + 1e-12:
            y = self.f(x)
            if y < min_y:
                min_y, min_x = y, x
            if y > max_y:
                max_y, max_x = y, x
            x += step

        return {
            "min": {"x": min_x, "y": min_y},
            "max": {"x": max_x, "y": max_y},
        }

    def find_roots(self, left, right, step=0.1):
        if step <= 0:
            raise ValueError("Шаг должен быть положительным.")
        if left >= right:
            raise ValueError("Левая граница должна быть меньше правой.")

        roots = []
        x = left
        prev_x = x
        prev_y = self.f(prev_x)
        x += step

        while x <= right + 1e-12:
            y = self.f(x)

            if abs(y) < 1e-9:
                roots.append(round(x, 6))
            elif prev_y * y < 0:
                # Линейная интерполяция для приближения корня
                root = prev_x - prev_y * (x - prev_x) / (y - prev_y)
                roots.append(round(root, 6))

            prev_x, prev_y = x, y
            x += step

        # удаляем близкие дубли
        uniq = []
        for r in sorted(roots):
            if not uniq or abs(r - uniq[-1]) > 1e-5:
                uniq.append(r)

        return {"roots": uniq}