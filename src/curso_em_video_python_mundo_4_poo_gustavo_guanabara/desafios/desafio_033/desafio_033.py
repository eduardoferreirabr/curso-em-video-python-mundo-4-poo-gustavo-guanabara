# implemente a seguinte estrutura de diagrama de classes.
# lista de cursos oficiais: ADM, ADS, ENG, CONT

# | Pessoa {abstract}   |
# -----------------------
# | **Atributos**       |
# | # _nome             |
# | # _nascimento       |
# | + @idade            |

# subclasse
# | Aluno               |
# -----------------------
# | **Atributos**       |
# | + cursos_oficiais  |
# | # _curso            |
# -----------------------
# | **Métodos**         |
# | + add_curso(curso)  |

from abc import ABC, abstractmethod
from datetime import date


class Pessoa(ABC):
    def __init__(self, nome: str, nascimento: int):
        self._nome = nome
        self._nascimento = None
        self.nascimento = nascimento  # Use o setter para validar o nascimento

    @property
    def nascimento(self):
        return self._nascimento

    @nascimento.setter
    def nascimento(self, ano: int):
        if 1900 <= ano <= date.today().year:
            self._nascimento = ano
        else:
            raise ValueError(
                "Ano de nascimento inválido. Deve estar entre 1900 e o ano atual."
            )

    @property
    def idade(self):
        return date.today().year - self._nascimento

    @idade.setter
    def idade(self, valor):
        raise PermissionError(
            "Você não pode alterar a idade diretamente. Altere a data de nascimento para atualizar a idade."
        )


class Aluno(Pessoa):
    cursos_oficiais = ["ADM", "ADS", "ENG", "CONT"]

    def __init__(self, nome: str, nascimento: int, curso: str):
        super().__init__(nome, nascimento)
        self._curso = None
        self.curso = curso  # Inicializa o curso com o valor fornecido

    @property
    def curso(self):
        return self._curso

    @curso.setter
    def curso(self, curso):
        if curso in Aluno.cursos_oficiais:
            self._curso = curso
        else:
            self._curso = None
            raise ValueError(
                f"Curso inválido. Escolha entre os cursos oficiais: {', '.join(self.cursos_oficiais)}"
            )

    def add_curso(self, curso):
        curso = curso.strip().upper()  # Remove espaços e converte para maiúsculas
        if 3 <= len(curso) <= 5:
            if curso not in Aluno.cursos_oficiais:
                Aluno.cursos_oficiais.append(curso)
        else:
            raise ValueError(
                "O curso deve ter entre 3 e 5 caracteres. Curso não adicionado."
            )
