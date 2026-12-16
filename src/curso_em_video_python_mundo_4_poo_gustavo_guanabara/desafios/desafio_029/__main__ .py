from desafio_029 import Diario


def main():
    d = Diario("1234")
    # print(d.senha)
    d.escrever("Hoje aprendi sobre classes em Python.")
    d.escrever("Estou gostando muito do curso!")
    d.escrever("Vou continuar praticando todos os dias.")
    d.escrever("Espero me tornar um programador melhor com o tempo.")
    d.escrever("A prática leva à perfeição, então vou me dedicar ao máximo.")
    try:
        d.ler("1234")  # Senha correta
    except PermissionError as e:
        print(f"Erro: {e}")

    try:
        d.ler("4321")  # Senha incorreta
    except PermissionError as e:
        print(f"Erro: {e}")

    try:
        d.senha = "caramelo"  # Tentativa de modificar a senha diretamente
    except PermissionError as e:
        print(f"Erro: {e}")

    try:
        d.ler("caramelo")  # Senha correta após alteração
    except PermissionError as e:
        print(f"Erro: {e}")


if __name__ == "__main__":
    main()
