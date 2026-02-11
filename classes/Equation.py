class Equation:
    def __init__(self, C: list, equal_sign: str = "=="):
        self.C = C
        self.equal_sign = equal_sign

    def print(self):
        # print(f'Уравнение с именем: "{self.name}"')
        i = 0
        while i < len(self.C) - 1:
            print(f"Индекс: {i}, X{i+1} {self.C[i]}")
            i += 1
        print(f"Bi = {self.C[i]}")

    def our_print(self):
        # print(f'Уравнение с именем: "{self.name}"')
        res = ""
        i = 0
        while i < len(self.C) - 1:
            coef = self.C[i]
            i += 1
            if coef == 0:
                continue
            
            if coef > 0 and i != 1:
                res += "+"

            if coef == 1:
                res += f"X{i}"
            elif coef == -1:
                res += f"-X{i}"
            else:
                res += str(coef) + f"X{i}"

        res += " " + self.equal_sign + " " + str(self.C[i])
        print(res)