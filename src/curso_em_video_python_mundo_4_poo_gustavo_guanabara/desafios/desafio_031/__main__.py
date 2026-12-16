from desafio_031 import Retangulo


def main():
    r = Retangulo(3, 8)
    try:
        r.base = 12
        r.altura = 7
        r.medidas = (3, 9)

    except (TypeError, ValueError, PermissionError) as e:
        print(f"Erro: {e}")

    print(r.medidas)  # Exibe as medidas do retângulo


if __name__ == "__main__":
    main()
