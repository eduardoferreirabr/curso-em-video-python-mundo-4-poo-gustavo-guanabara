# simule um diário secreto orientado a objetos

# | Diario          |
# -------------------
# | **Atributos**   |
# | - __segredos[]  |
# | - __senha       |
# -------------------
# | **Métodos**     |
# | + escrever(msg) |
# | + ler(senha)    |


class Diario:
    def __init__(self, senha):
        self.__segredos = []
        self.__senha = senha

    def escrever(self, msg):
        self.__segredos.append(msg)

    def ler(self, senha):
        if senha == self.__senha:
            print("Diário LIBERADO!")
            for segredo in self.__segredos:
                print(segredo)
            return None
        else:
            return "Senha incorreta. Acesso negado."
