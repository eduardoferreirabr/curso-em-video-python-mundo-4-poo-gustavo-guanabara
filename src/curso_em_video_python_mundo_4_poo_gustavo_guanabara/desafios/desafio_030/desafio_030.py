# crie uma classe que gerencie a hash SHA256 de uma senha

# | Credencial      |
# -------------------
# | **Atributos**   |
# | + @senha        |
# | - __hash        |
# -------------------
# | **Métodos**     |
# | + validar(chave)|

from hashlib import sha256


class Credencial:
    def __init__(self):
        self.__hash = None

    @property
    def senha(self):
        return self.__hash

    @senha.setter
    def senha(self, chave):
        if len(chave) > 0:
            self.__hash = sha256(chave.encode("utf-8")).hexdigest()
        else:
            raise ValueError("A senha não pode ser vazia.")

    def validar(self, chave):
        usuario = sha256(chave.encode("utf-8")).hexdigest()
        if usuario == self.__hash:
            print("Senha válida!")
            return True
        else:
            print("Senha inválida!")
            return False


# alternativa do código acima, sem utilização de @property

# from hashlib import sha256


# class Credencial:
#     def __init__(self):
#         self.__hash = None

#     # ---------- Getter / Setter ----------
#     def get_senha(self):
#         """Retorna o hash SHA-256 da senha (não a senha em texto puro)."""
#         return self.__hash

#     def set_senha(self, chave):
#         if len(chave) > 0:
#             self.__hash = sha256(chave.encode("utf-8")).hexdigest()
#         else:
#             raise ValueError("A senha não pode ser vazia.")

#     # ---------- Métodos ----------
#     def validar(self, chave):
#         usuario = sha256(chave.encode("utf-8")).hexdigest()
#         if usuario == self.__hash:
#             print("Senha válida!")
#             return True
#         else:
#             print("Senha inválida!")
#             return False
