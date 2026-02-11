# python -m main
from init_data import get_data_var1, get_data_var2
from classes import Equation, TargetFunc

def start_sistem_equation():
    print("Начальные данные: ")

    data_dct = get_data_var2()
    equations = data_dct["equations"]
    targetF = data_dct["target"]
    var_constraints = data_dct[ "var_constraints"]

    for el in equations:
        el.our_print()
    targetF.our_print()
    for i in range(len(var_constraints)):
        if var_constraints[i] is None:
            print(f"Для элемента X{i+1} нет условия!")
            continue
        print(f"X{i+1} {var_constraints[i]} 0")

    print("\nДанные в канонической форме: ")
    our_sistem = convert_to_canonical(equation_arr=equations, target_func=targetF, var_constraints=var_constraints)

    matrix = []
    for el in our_sistem:
        el.our_print()
        matrix.append(el.C)

    form_start_table(matrix)

def search_for_basis(matrix) -> list[int]:
    # Базисная переменная должна:
    # 1. Иметь коэффициент 1 или -1 в ровно одном ограничении
    # 2. В остальных ограничениях иметь коэффициент 0

    # Проходимся по каждому столбцу матрицы
    num_rows = len(matrix) - 1 # Без Zi
    num_column = len(matrix[0]) - 1 # Без Bi
    basis_indices = []

    for i in range(num_column):
        not_zero_count = 0
        last_coeff = 0
        for j in range(num_rows):
            cur_coeff = matrix[j][i]

            if cur_coeff != 0:
                not_zero_count += 1
                last_coeff = cur_coeff
        
        if not_zero_count == 1:
            if last_coeff == 1 or last_coeff == -1:
                basis_indices.append(i)

    print(f"Индексы базисных: {basis_indices}")
    return basis_indices

def form_start_table(matrix):
    heads_rows = search_for_basis(matrix)

    heads_columns = []  
    for i in range(len(matrix[0]) - 1):
        heads_columns.append(f"X{i + 1}")
    heads_columns.append("Bi")
    print_table(matrix, heads_rows, heads_columns, "НАЧАЛЬНАЯ СИМПЛЕКС ТАБЛИЦА")
    simplex(matrix, heads_rows, heads_columns)

def print_table(matrix, heads_rows: list[int], heads_columns: list[str], table_name: str):
    print("\n" + "="*60)
    print(table_name)
    print("="*60)

    # Вывод заголовков
    print("Базис", end="\t")
    for h in heads_columns:
        print(f"{h:>8}", end="")
    print()
    
    # Вывод строк ограничений
    for i in range(len(heads_rows)):
        print(f"X{heads_rows[i] + 1}", end="\t")  # базисные переменные
        for val in matrix[i]:
            print(f"{val:>8.2f}", end="")
        print()
    
    # Вывод целевой строки
    print("Z  ", end="\t")
    for val in matrix[-1]:
        if val != "Z":
            print(f"{val:>8.2f}", end="")
    print()

def simplex(matrix, heads_rows: list[int], heads_columns: list[str]):   
    iteration = 1
    max_iteration = 10
    last_value = matrix[-1][-1]

    while True and iteration <= max_iteration:
        print(f"\n-= ПРОМЕЖУТОЧНЫЕ ВЫЧИСЛЕНИЯ =-")
        # 1. Шаг: Проверка на оптимальность допустимого базиса
        # Bi >= 0
        for row in matrix[:-1]:
            if row[-1] < 0:
                print(f"Решение не является допустимым!")
                print(f"Bi строки {row} < 0, т.е. {row[-1]}!")
                return
        
        # Zi >= 0 
        min_id = 0
        last_row = matrix[-1]
        for i in range(1, len(last_row)):
            if last_row[min_id] > last_row[i]:
                min_id = i

        if last_row[min_id] >= 0:
            print("Достигнуто оптимальное решение!")
            break
        
        # 2. Шаг: Определение разрешающего столбца
        # Необходимо определить индексы элементов столбца > 0
        perm_column = []
        for i in range(len(matrix)):
            perm_column.append(matrix[i][min_id])
        print(F"Найден разрешающий столбец X{min_id+1}: {[f'{x:.2f}' for x in perm_column]}")

        # Шаг 3: Проверить чтобы все элементы разрешающего столбца НЕ были <= 0
        flag_pos = False
        for el in perm_column:
            if el > 0:
                flag_pos = True
                break

        if not flag_pos:
            print("Все элементы разрешающего столбца <= 0! Z_max стремится к бесконечности!")
            return

        # Шаг 4: Вычисление комплексных отношений для положительных элементов разр столбца
        # Шаг 5: Определение разрешающей строки
        # Найти все индексы элементов стобца, которые > 0 
        index_st = []
        for i in range(len(perm_column)):
            if perm_column[i] > 0:
                index_st.append(i)
        print(f"Список индексов элементов разрешающего столбца > 0: {index_st}")

        # Найти наименьшее симлексное отношение Si
        min_Si = matrix[index_st[0]][-1] / perm_column[index_st[0]]
        min_Si_id = index_st[0]
        for i in range(1, len(index_st)):
            cur_Si = matrix[index_st[i]][-1] / perm_column[index_st[i]]
            if cur_Si < min_Si:
                min_Si = cur_Si
                min_Si_id = index_st[i]
        print(f"Строка X{heads_rows[min_Si_id] + 1} с наименьшим симплексным отношением: {min_Si:.2f}")

        # Шаг 6: Нормирование разрешающей строки
        for i in range(len(matrix[min_Si_id])):
            matrix[min_Si_id][i] = matrix[min_Si_id][i] / perm_column[min_Si_id]
        perm_row = matrix[min_Si_id]
        print(f"Разрешающая строка после деления на {perm_column[min_Si_id]}: {[f'{x:.2f}' for x in perm_row]}")

        # Шаг 7: Переход к новому базису
        # Теперь от элемента 1 необходимо, чтобы в столбце и сверху и снизу были 0
        for i in range(len(matrix)):
            if i == min_Si_id: # Пропустить разрешающую строку
                continue

            # Необходимо определить множитель для строки, чтобы был 0
            multipl = -1 * matrix[i][min_id]

            # Складываем строку с разрешающей строкой
            new_row = matrix[i]
            for j in range(len(new_row)):
                new_row[j] = multipl * perm_row[j] + new_row[j]

            matrix[i] = new_row

        # Анализ последнего элемента
        new_last_value = matrix[-1][-1]
        print(f"Прошлое значение Z/Bi: {last_value:.2f}, Новое: {new_last_value:.2f}")
        if new_last_value >= last_value:
            print(f"Z/Bi УВЕЛИЧИЛОСЬ или осталось прежнем")
        else:
            print(f"Z/Bi УМЕНЬШИЛОСЬ :(")
        last_value = new_last_value

        # Поменять названия строк базисов/№ итерации для правильного отображения таблицы
        heads_rows[min_Si_id] = min_id
        print_table(matrix=matrix, heads_rows=heads_rows, heads_columns=heads_columns, table_name=f"ИТЕРАЦИЯ №{iteration}")
        iteration += 1

    if iteration >= max_iteration:
        print("Выход за пределы MAX_ITERATION")
    else:
        print(f"Z_max = {matrix[-1][-1]:.2f}")
        for i in range(len(heads_rows)):
            print(f"X{heads_rows[i] + 1} = {matrix[i][-1]:.2f}")

def convert_to_canonical(equation_arr: list[Equation], target_func: TargetFunc, var_constraints: list[str] = None) -> list:
    result = []

    # Определить кол-во новых неизвестных
    add_X = 0
    for eq in equation_arr:
        if eq.equal_sign == "==":
            continue
        elif eq.equal_sign == "<=" or ">=":
            add_X += 1
        else:
            print("ERROR in add_X!")
    
    new_len_c = len(equation_arr[0].C) + add_X

    id_n = 0
    for eq in equation_arr:
        new_C = [0] * new_len_c
        
        if eq.equal_sign == "==":
            # Все элементы кроме конца
            for i in range(len(eq.C) - 1):
                new_C[i] = eq.C[i]

            # Конец
            new_C[-1] = eq.C[-1]
            new_eq = Equation(new_C, "==")
            result.append(new_eq)

        elif eq.equal_sign == "<=":
            # Добавляем дополнительную переменную со знаком +
            for i in range(len(eq.C) - 1):
                new_C[i] = eq.C[i]

            # Добавление неизвестной
            new_C[id_n + len(eq.C) - 1] = 1
            # Конец
            new_C[-1] = eq.C[-1]
            new_eq = Equation(new_C, "==")
            result.append(new_eq)
            id_n += 1
            
        elif eq.equal_sign == ">=":
            # Добавляем дополнительную переменную со знаком -
            for i in range(len(eq.C) - 1):
                new_C[i] = eq.C[i]

            # Добавление неизвестной
            new_C[id_n + len(eq.C) - 1] = -1
            # Конец
            new_C[-1] = eq.C[-1]
            new_eq = Equation(new_C, "==")
            result.append(new_eq)
            id_n += 1

    # Добавление 0 к целевой функции
    new_tg_C = target_func.C
    for i in range(len(target_func.C), len(result[0].C)):
        new_tg_C.append(0)
    target_func.C = new_tg_C
    result.append(target_func)

    return result

def main():
    start_sistem_equation()

main()