from desafio_030 import Credencial


def main():
    c = Credencial()
    c.senha = str(input("Digite a senha: "))
    print(c.senha)

    c.validar("1234")


if __name__ == "__main__":
    main()
