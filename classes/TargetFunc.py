class TargetFunc:
    def __init__(self, C: list, obj_type: str = "max"):
        new_C = []
        if obj_type == "max":
            for i in range(len(C)):
                new_C.append(C[i] * (-1))
        else:
            for i in range(len(C) - 1):
                new_C.append(C[i])

        self.C = new_C

    def our_print(self):
        res = ""
        i = 0
        while i < len(self.C):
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

        res += "+Z == 0"
        print(res)