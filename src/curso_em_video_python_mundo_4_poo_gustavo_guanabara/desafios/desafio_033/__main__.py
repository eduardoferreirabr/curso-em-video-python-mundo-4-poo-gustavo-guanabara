from desafio_033 import *


def main():
    # p = Pessoa("Gustavo", 1978)
    # p.nascimento = 1943
    # print(p.idade)  # Deve imprimir a idade correta com base no ano atual

    a = Aluno("Marcia", 2010, "ADM")
    b = Aluno("Pedro", 2015, "ENG")

    a.add_curso("MODA")

    print(b.cursos_oficiais)  # Deve incluir "MODA" na lista de cursos oficiais
    print(a.__dict__)


if __name__ == "__main__":
    main()
