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
    def __init__(self, senha="CeV!@"):
        self.__segredos = []
        self.__senha = senha.strip()

    def escrever(self, msg):
        if isinstance(msg, str) and len(msg) > 0:
            self.__segredos.append(msg.strip())

    def ler(self, senha=None):
        if senha != self.__senha:
            raise PermissionError("Senha incorreta. Acesso negado.")
        else:
            print("Diário LIBERADO!")
            for segredo in self.__segredos:
                print(f"- {segredo}")
            return None

    @property
    def senha(self):
        raise PermissionError("A senha não pode ser acessada diretamente.")

    @senha.setter
    def senha(self, nova_senha):
        nova_senha = nova_senha.strip()
        if not nova_senha:
            raise ValueError("A senha não pode ser vazia.")
        self.__senha = nova_senha


# alternativa do código acima, sem utilização de @property


# class Diario:
#     def __init__(self, senha="CeV!@"):
#         self.__segredos = []
#         self.__senha = None

#     # ---------- Getters / Setters ----------
#     def get_senha(self):
#         """Getter bloqueado: a senha nunca é exposta."""
#         raise PermissionError("A senha não pode ser acessada diretamente.")

#     def set_senha(self, nova_senha):
#         nova_senha = nova_senha.strip()
#         if not nova_senha:
#             raise ValueError("A senha não pode ser vazia.")
#         self.__senha = nova_senha

#     # ---------- Métodos ----------
#     def escrever(self, msg):
#         self.__segredos.append(msg)

#     def ler(self, senha=None):
#         if senha == self.__senha:
#             print("Diário LIBERADO!")
#             for segredo in self.__segredos:
#                 print(f"- {segredo}")
#             return None
#         else:
#             return "Senha incorreta. Acesso negado."
