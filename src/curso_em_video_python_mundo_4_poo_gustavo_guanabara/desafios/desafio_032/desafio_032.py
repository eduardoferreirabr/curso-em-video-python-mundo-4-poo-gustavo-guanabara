# aprimore o exercicio ContaBancaria, aplicando conceitos de encapsulamento.

# ContaBancaria
# ---------------------------
# **Atributos**
# # _id
# # _titular
# - __saldo
# - __hash
# + @nome
# ---------------------------
# **Métodos**
# + validar_senha(chave)
# + pede_senha()
# + sacar(valor,chave)
# + depositar(valor)

from hashlib import sha256

from pwinput import pwinput


class ContaBancaria:
    """Cria uma conta bancária e permite fazer saques e depósitos."""

    def __init__(self, id: int, nome: str = None, saldo: float = 0, chave: str = None):
        self._id = id  # protegido (#)
        self._titular = nome  # protegido (#)
        self.__saldo = saldo  # privado (-)
        if chave is None:
            chave = self.pede_senha()
        self.__hash = sha256(chave.encode()).hexdigest()
        print(
            f"Conta {self._id} criada com sucesso. Saldo atual de R$ {self.__saldo:,.2f}"
        )

    def __str__(self):
        # return f"A conta {self.id} de {self._} tem R${self.saldo:,.2f} de saldo."
        return f"Estado atual da conta: {self.__dict__}"

    def pede_senha(self):

        while True:
            senha = str(pwinput("Digite a senha: ").strip())
            if len(senha) >= 6:
                break
        return senha

    def validar_senha(self, chave):
        usuario = sha256(chave.encode()).hexdigest()
        return usuario == self.__hash

    def depositar(self, valor):
        valor = abs(valor)
        self.__saldo += valor
        print(f"Depósito autorizado de R$ {valor:,.2f} autorizado na conta {self._id}")

    def sacar(self, valor: float, chave: str = None):
        if chave is None:
            chave = self.pede_senha()
        if self.validar_senha(chave):
            valor = abs(valor)
            if valor > self.__saldo:
                print(
                    f"Saque NEGADO de R$ {valor:,.2f} na conta {self._id}: SALDO INSUFICIENTE"
                )
            else:
                self.__saldo -= valor
                print(f"Saque de R$ {valor:,.2f} autorizado na conta {self._id}")
        else:
            print(
                f"Saque NEGADO de R$ {valor:,.2f} na conta {self._id}: SENHA INVÁLIDA"
            )

    @property
    def nome(self):
        return self._titular

    @nome.setter
    def nome(self, novo_nome: str = None):
        chave = self.pede_senha()
        if self.validar_senha(chave):
            if len(novo_nome) >= 5:
                self._titular = novo_nome
            print(f"Nome do titular alterado para {novo_nome}")
        else:
            print(f"Senha inválida. Nome do titular não alterado.")


# from hashlib import sha256

# from pwinput import pwinput


# class ContaBancaria:
#     """Cria uma conta bancária e permite fazer saques e depósitos."""

#     def __init__(
#         self,
#         id: int,
#         nome: str = None,
#         saldo: float = 0,
#         chave: str = None,
#     ):
#         self._id = id
#         self._titular = nome
#         self.__saldo = saldo

#         if chave is None:
#             chave = self.pede_senha()

#         self.__hash = sha256(chave.encode()).hexdigest()

#         print(
#             f"Conta {self._id} criada com sucesso. "
#             f"Saldo atual de R$ {self.__saldo:,.2f}"
#         )

#     def __str__(self) -> str:
#         return f"Estado atual da conta: {self.__dict__}"

#     def pede_senha(self) -> str:
#         """Solicita uma senha com pelo menos seis caracteres."""

#         while True:
#             senha = pwinput("Digite a senha: ").strip()

#             if len(senha) >= 6:
#                 return senha

#             print("A senha deve possuir pelo menos 6 caracteres.")

#     def validar_senha(self, chave: str) -> bool:
#         """Verifica se a senha informada corresponde à senha cadastrada."""

#         usuario = sha256(chave.encode()).hexdigest()

#         return usuario == self.__hash

#     def depositar(self, valor: float) -> None:
#         """Realiza um depósito na conta."""

#         valor = abs(valor)
#         self.__saldo += valor

#         print(f"Depósito de R$ {valor:,.2f} autorizado na conta {self._id}")

#     def sacar(self, valor: float, chave: str = None) -> None:
#         """Realiza um saque mediante autenticação."""

#         if chave is None:
#             chave = self.pede_senha()

#         valor = abs(valor)

#         if not self.validar_senha(chave):
#             print(
#                 f"Saque NEGADO de R$ {valor:,.2f} na conta {self._id}: SENHA INVÁLIDA"
#             )
#             return

#         if valor > self.__saldo:
#             print(
#                 f"Saque NEGADO de R$ {valor:,.2f} "
#                 f"na conta {self._id}: SALDO INSUFICIENTE"
#             )
#             return

#         self.__saldo -= valor

#         print(f"Saque de R$ {valor:,.2f} autorizado na conta {self._id}")

#     def get_nome(self) -> str:
#         """Retorna o nome do titular."""

#         return self._titular

#     def set_nome(self, novo_nome: str) -> None:
#         """Altera o nome do titular mediante autenticação."""

#         chave = self.pede_senha()

#         if not self.validar_senha(chave):
#             print("Senha inválida. Nome do titular não alterado.")
#             return

#         if not novo_nome or len(novo_nome.strip()) < 5:
#             print("Nome inválido. Informe pelo menos 5 caracteres.")
#             return

#         self._titular = novo_nome.strip()

#         print(f"Nome do titular alterado para {self._titular}")
