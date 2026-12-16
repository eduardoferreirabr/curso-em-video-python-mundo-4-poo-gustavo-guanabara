# crie uma classe que represente um retângulo pelas suas medidas e área.

# | Retângulo       |
# -------------------
# | **Atributos**   |
# | # _base         |
# | # _altura       |
# | # _area         |
# | + @ base        |
# | + @ altura      |
# | + _area         |
# | + @medidas      |
# -------------------


class Retangulo:
    def __init__(self, base=1, altura=1):
        self._base = None
        self._altura = None
        self._area = None

        self.base = base  # passa pela validação
        self.altura = altura  # passa pela validação

    @property
    def base(self):
        return self._base

    @base.setter
    def base(self, valor):
        if not isinstance(valor, (int, float)):
            raise TypeError("A base deve ser um valor positivo.")
        if valor <= 0:
            raise ValueError("A base deve ser um valor positivo.")
        else:
            self._base = valor

    # ------------------------------------------------------------
    @property
    def altura(self):
        return self._altura

    @altura.setter
    def altura(self, valor):
        if not isinstance(valor, (int, float)):
            raise TypeError("A altura deve ser um valor positivo.")
        if valor <= 0:
            raise ValueError("A altura deve ser um valor positivo.")
        else:
            self._altura = valor

    # ------------------------------------------------------------
    @property
    def area(self):
        return self._base * self._altura

    @area.setter
    def area(self, valor):
        raise PermissionError("A área não pode ser definida diretamente.")

    # ------------------------------------------------------------
    @property
    def medidas(self):
        return f"Base: {self.base}\nAltura: {self.altura}\nÁrea: {self.area}"

    @medidas.setter
    def medidas(self, valores: tuple):
        if not isinstance(valores, tuple):
            raise TypeError(
                "As medidas devem ser fornecidas como uma tupla de dois valores (base, altura)."
            )

        if len(valores) != 2:
            raise SyntaxError(
                "As medidas devem ser fornecidas como uma tupla de dois valores (base, altura)."
            )

        if isinstance(valores[0], (int, float)) and valores[0] >= 0:
            self.base = valores[0]
        else:
            raise ValueError("A base deve ser um valor positivo.")

        if isinstance(valores[1], (int, float)) and valores[1] >= 0:
            self.altura = valores[1]
        else:
            raise ValueError("A altura deve ser um valor positivo.")


# alternativa do código acima, sem utilização de @property


# class Retangulo:
#     def __init__(self, base=1, altura=1):
#         self._base = None
#         self._altura = None
#         self._area = None

#         self.set_base(base)      # passa pela validação
#         self.set_altura(altura)  # passa pela validação

#     def get_base(self):
#         return self._base

#     def set_base(self, valor):
#         if not isinstance(valor, (int, float)):
#             raise TypeError("A base deve ser um valor positivo.")
#         if valor <= 0:
#             raise ValueError("A base deve ser um valor positivo.")
#         else:
#             self._base = valor

#     # ------------------------------------------------------------
#     def get_altura(self):
#         return self._altura

#     def set_altura(self, valor):
#         if not isinstance(valor, (int, float)):
#             raise TypeError("A altura deve ser um valor positivo.")
#         if valor <= 0:
#             raise ValueError("A altura deve ser um valor positivo.")
#         else:
#             self._altura = valor

#     # ------------------------------------------------------------
#     def get_area(self):
#         return self._base * self._altura

#     def set_area(self, valor):
#         raise PermissionError("A área não pode ser definida diretamente.")

#     # ------------------------------------------------------------
#     def get_medidas(self):
#         return f"Base: {self.get_base()}\nAltura: {self.get_altura()}\nÁrea: {self.get_area()}"

#     def set_medidas(self, valores: tuple):
#         if not isinstance(valores, tuple):
#             raise TypeError(
#                 "As medidas devem ser fornecidas como uma tupla de dois valores (base, altura)."
#             )

#         if len(valores) != 2:
#             raise SyntaxError(
#                 "As medidas devem ser fornecidas como uma tupla de dois valores (base, altura)."
#             )

#         if isinstance(valores[0], (int, float)) and valores[0] >= 0:
#             self.set_base(valores[0])
#         else:
#             raise ValueError("A base deve ser um valor positivo.")

#         if isinstance(valores[1], (int, float)) and valores[1] >= 0:
#             self.set_altura(valores[1])
#         else:
#             raise ValueError("A altura deve ser um valor positivo.")
