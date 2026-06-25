from flask import Flask, jsonify, render_template, request

from mathlib.equation_solver import EquationSolver
from mathlib.function_analyzer import FunctionAnalyzer
from mathlib.matrix import Matrix
from mathlib.vector import Vector

app = Flask(__name__)


def ok(data):
    return jsonify({"success": True, "data": data})


def fail(message):
    return jsonify({"success": False, "error": message}), 400


@app.route("/")
def index():
    return render_template("index.html")


@app.post("/api/vector")
def vector_api():
    try:
        payload = request.get_json(force=True)
        operation = payload.get("operation")
        v1 = Vector(payload.get("v1", []))
        v2_data = payload.get("v2")
        scalar = payload.get("scalar")

        if operation == "length":
            return ok({"result": v1.length()})

        if operation == "dot":
            v2 = Vector(v2_data)
            return ok({"result": v1.dot(v2)})

        if operation == "angle":
            v2 = Vector(v2_data)
            return ok({"result": v1.angle_with(v2)})

        if operation == "add":
            v2 = Vector(v2_data)
            return ok({"result": (v1 + v2).coords})

        if operation == "sub":
            v2 = Vector(v2_data)
            return ok({"result": (v1 - v2).coords})

        if operation == "scale":
            return ok({"result": (v1 * float(scalar)).coords})

        if operation == "collinear":
            v2 = Vector(v2_data)
            return ok({"result": v1.is_collinear(v2)})

        return fail("Неизвестная операция для вектора.")
    except Exception as e:
        return fail(str(e))


@app.post("/api/matrix")
def matrix_api():
    try:
        payload = request.get_json(force=True)
        operation = payload.get("operation")
        m1 = Matrix(payload.get("m1", []))
        m2_data = payload.get("m2")
        v_data = payload.get("vector")
        b_data = payload.get("b")

        if operation == "add":
            m2 = Matrix(m2_data)
            return ok({"result": (m1 + m2).data})

        if operation == "sub":
            m2 = Matrix(m2_data)
            return ok({"result": (m1 - m2).data})

        if operation == "mul_matrix":
            m2 = Matrix(m2_data)
            return ok({"result": (m1 * m2).data})

        if operation == "mul_vector":
            vec = Vector(v_data)
            return ok({"result": m1.multiply_vector(vec).coords})

        if operation == "transpose":
            return ok({"result": m1.transpose().data})

        if operation == "det":
            return ok({"result": m1.determinant()})

        if operation == "gauss":
            if b_data is None:
                raise ValueError("Для метода Гаусса нужен вектор b.")
            return ok({"result": m1.solve_gauss(b_data)})

        return fail("Неизвестная операция для матрицы.")
    except Exception as e:
        return fail(str(e))


@app.post("/api/equation")
def equation_api():
    try:
        payload = request.get_json(force=True)
        operation = payload.get("operation")
        solver = EquationSolver()

        if operation == "linear":
            a = float(payload.get("a"))
            b = float(payload.get("b"))
            return ok({"result": solver.solve_linear(a, b)})

        if operation == "quadratic":
            a = float(payload.get("a"))
            b = float(payload.get("b"))
            c = float(payload.get("c"))
            return ok({"result": solver.solve_quadratic(a, b, c)})

        if operation == "system":
            matrix = Matrix(payload.get("matrix", []))
            b = payload.get("b", [])
            return ok({"result": solver.solve_system(matrix, b)})

        return fail("Неизвестная операция для уравнения.")
    except Exception as e:
        return fail(str(e))


@app.post("/api/function")
def function_api():
    try:
        payload = request.get_json(force=True)
        operation = payload.get("operation")
        coeffs = payload.get("coeffs", {})
        analyzer = FunctionAnalyzer(coeffs)

        left = float(payload.get("left"))
        right = float(payload.get("right"))
        step = float(payload.get("step", 0.1))

        if operation == "minmax":
            return ok({"result": analyzer.find_min_max(left, right, step)})

        if operation == "roots":
            return ok({"result": analyzer.find_roots(left, right, step)})

        return fail("Неизвестная операция для функции.")
    except Exception as e:
        return fail(str(e))


if __name__ == "__main__":
    app.run(debug=True)