# crie a seguinte estrutura de classes para calcular bônus salarial
# Bônus Gerente: 15%
# Bônus Designer: 8%
# Bônus Desenvolvedor: 10%

# Funcionário {abstract}
# ---------------------------
# | **Atributos**
# | # nome
# | - __salario
# ---------------------------
# | **Métodos**
# | + calcular_bonus()

# subclasse de Funcionário
# Gerente
# ---------------------------
# **Atributos**
# ---------------------------
# **Métodos**

# subclasse de Funcionário
# Designer
# ---------------------------
# **Atributos**
# ---------------------------
# **Métodos**

# subclasse de Funcionário
# Desenvolvedor
# ---------------------------
# **Atributos**
# ---------------------------
# **Métodos**

from abc import ABC, abstractmethod


class Funcionario(ABC):
    def __init__(self, nome, salario):
        self.nome = nome
        self.__salario = salario

    @abstractmethod
    def calcular_bonus(self):
        pass

    # def __str__(self):
    #     return f"{self.nome} ganha {self.__salario} e por ser {} o bônus será de {}"


class Gerente(Funcionario):
    def calcular_bonus(self):
        pass


class Designer(Funcionario):
    def calcular_bonus(self):
        pass


class Desenvolvedor(Funcionario):
    def calcular_bonus(self):
        pass
