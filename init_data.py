from classes.TargetFunc import TargetFunc
from classes.Equation import Equation

def get_data_var1() -> dict:
    # 2X1 - X2 + X3 <= 1
    uravnenie1 = Equation([2, -1, 1, 1], "<=")
    # -4X1 + 2X2 - X3 <= 2
    uravnenie2 = Equation([-4, 2, -1, 2], "<=")
    # 3X1 + X3 <= 5
    uravnenie3 = Equation([3, 0, 1, 5], "<=")

    # Целевая функция: Z == -X1+X2+3X3 --> MAX
    targetF = TargetFunc([-1, 1, 3], obj_type="max")

    # Условия на переменные: x1, x2, x3 >= 0
    var_constraints = [">=", ">=", ">="]

    return {
        "equations": [uravnenie1, uravnenie2, uravnenie3],
        "target": targetF,
        "var_constraints": var_constraints
    }

def get_data_var2() -> dict:
    # 0.02X1 + 0.04X2 <= 24
    uravnenie1 = Equation([0.02, 0.04, 24], equal_sign="<=")
    # 0.01X1 + 0.04X2 <= 16
    uravnenie2 = Equation([0.01, 0.04, 16], equal_sign="<=")

    # Целевая функция: Z == 0.01X1+0.3X2 --> MAX
    targetF = TargetFunc([0.1, 0.3], obj_type="max")

    # Условия на переменные: x1, x2 >= 0
    var_constraints = [">=", ">="]

    return {
        "equations": [uravnenie1, uravnenie2],
        "target": targetF,
        "var_constraints": var_constraints
    }