class EquationSolver:
    def solve_linear(self, a, b):
        if abs(a) < 1e-12:
            if abs(b) < 1e-12:
                return "Бесконечно много решений."
            return "Нет решений."
        x = -b / a
        return {"x": x}

    def solve_quadratic(self, a, b, c):
        if abs(a) < 1e-12:
            return {"type": "linear_case", "result": self.solve_linear(b, c)}

        d = b * b - 4 * a * c
        if d > 1e-12:
            x1 = (-b + d ** 0.5) / (2 * a)
            x2 = (-b - d ** 0.5) / (2 * a)
            return {"discriminant": d, "x1": x1, "x2": x2}
        if abs(d) <= 1e-12:
            x = -b / (2 * a)
            return {"discriminant": d, "x": x}
        return {"discriminant": d, "message": "Действительных корней нет."}

    def solve_system(self, matrix, b):
        roots = matrix.solve_gauss(b)
        return {"roots": roots, "pretty": ", ".join([f"x{i+1}={v:.6g}" for i, v in enumerate(roots)])}