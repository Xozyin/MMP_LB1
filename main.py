# python -m main
from init_data import get_data_var1, get_data_var2
from classes.Equation import Equation
from classes.TargetFunc import TargetFunc
from classes.Simplex import Simplex

def main():
    print("Начальные данные: ")

    data_dct = get_data_var2()
    equations: list[Equation] = data_dct["equations"]
    targetF: TargetFunc = data_dct["target"]
    var_constraints: list[str] = data_dct[ "var_constraints"]

    for el in equations:
        el.our_print()
    targetF.our_print()
    for i in range(len(var_constraints)):
        if var_constraints[i] is None:
            print(f"Для элемента X{i+1} нет условия!")
            continue
        print(f"X{i+1} {var_constraints[i]} 0")

    simp = Simplex(equation_arr=equations, target_func=targetF, var_constraints=var_constraints)
    simp.print_canonical()
    simp.form_start_table()

main()