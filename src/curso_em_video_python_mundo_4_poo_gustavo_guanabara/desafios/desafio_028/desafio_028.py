# implemente um termostato orientado a objetos.

# características do termostato:
# - mínimo de 16 graus celsius
# - máximo de 30 graus celsius
# - quado ligado está em 24 graus celsius
# - incremento de temperatura de 0.5 grau celsius


# | Termostato          |
# -----------------------
# | **Atributos**       |
# | - __temperatura     |
# | + @temperatura      |
# | + @ftemperatura     |
# -----------------------


class Termostato:
    TEMP_INICIAL = 24.0
    TEMP_MIN = 16.0
    TEMP_MAX = 30.0

    def __init__(self):
        self.__temperatura = self.TEMP_INICIAL  # temperatura inicial

    @property
    def temperatura(self):
        return self.__temperatura

    @temperatura.setter
    def temperatura(self, valor):
        if valor % 0.5 != 0:
            raise ValueError("A temperatura deve ser um múltiplo de 0.5 graus Celsius.")
        if valor < self.TEMP_MIN:
            self.__temperatura = self.TEMP_MIN
        elif valor > self.TEMP_MAX:
            self.__temperatura = self.TEMP_MAX
        else:
            self.__temperatura = valor

    @property
    def ftemperatura(self):
        return f"{self.__temperatura:.1f} °C"

    def aumentar_temperatura(self):
        if self.__temperatura < self.TEMP_MAX:
            self.__temperatura += 0.5
        else:
            print("Temperatura máxima atingida.")

    def diminuir_temperatura(self):
        if self.__temperatura > self.TEMP_MIN:
            self.__temperatura -= 0.5
        else:
            print("Temperatura mínima atingida.")


# alternativa do código acima, sem utilização de @property

# class Termostato:
#     TEMP_INICIAL = 24.0
#     TEMP_MIN = 16.0
#     TEMP_MAX = 30.0

#     def __init__(self):
#         self.__temperatura = self.TEMP_INICIAL  # temperatura inicial

#     def get_temperatura(self):
#         return self.__temperatura

#     def set_temperatura(self, valor):
#         if valor % 0.5 != 0:
#             raise ValueError("A temperatura deve ser um múltiplo de 0.5 graus Celsius.")
#         if valor < self.TEMP_MIN:
#             self.__temperatura = self.TEMP_MIN
#         elif valor > self.TEMP_MAX:
#             self.__temperatura = self.TEMP_MAX
#         else:
#             self.__temperatura = valor

#     def get_ftemperatura(self):
#         return f"{self.__temperatura:.1f} °C"

#     def aumentar_temperatura(self):
#         if self.__temperatura < self.TEMP_MAX:
#             self.__temperatura += 0.5
#         else:
#             print("Temperatura máxima atingida.")

#     def diminuir_temperatura(self):
#         if self.__temperatura > self.TEMP_MIN:
#             self.__temperatura -= 0.5
#         else:
#             print("Temperatura mínima atingida.")
