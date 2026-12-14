from desafio_028 import Termostato


def main():
    t = Termostato()
    try:
        t.temperatura = 25.0
        print(t.ftemperatura)  # Saída: 25.0 °C

        t.aumentar_temperatura()
        print(t.ftemperatura)  # Saída: 25.5 °C

        t.diminuir_temperatura()
        print(t.ftemperatura)  # Saída: 25.0 °C

        t.temperatura = 15.0  # Deve ajustar para a temperatura mínima (16.0 °C)
        print(t.ftemperatura)  # Saída: 16.0 °C

        t.temperatura = 31.0  # Deve ajustar para a temperatura máxima (30.0 °C)
        print(t.ftemperatura)  # Saída: 30.0 °C

        t.temperatura = 22.3  # Deve levantar ValueError

    except ValueError as e:
        print(f"Erro: {e}")

    print(
        f"A temperatura atual é de: {t.ftemperatura}"
    )  # Saída: A temperatura atual é de: 30.0 °C


if __name__ == "__main__":
    main()
