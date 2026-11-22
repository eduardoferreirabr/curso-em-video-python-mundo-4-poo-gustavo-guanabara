#  Fase 20

## Tópicos abordados na Aula

- 00:00 - O R de Read: listagem e busca de dados
- 01:08 - Continuação do projeto CRUD em Python
- 02:29 - Patrocínio: Hostnet
- 03:21 - Criando a função de listar pessoas
- 04:12 - Conexão com o banco e tratamento de erros
- 05:27 - Consultando dados com SELECT e ORDER BY
- 06:16 - Verificando se existem registros cadastrados
- 07:22 - Organizando a exibição dos dados em tabela
- 09:30 - Percorrendo os registros com for
- 10:00 - Testando a listagem de pessoas
- 10:52 - Ordenação alfabética e ordem de cadastro
- 12:20 - Preparando a busca de pessoas pelo nome
- 13:35 - Recebendo e validando o termo da pesquisa
- 14:32 - Criando a consulta com SELECT, WHERE e LIKE
- 15:28 - Buscando nomes com caracteres curinga
- 16:32 - Parâmetros SQL e prevenção contra SQL Injection
- 17:14 - Exibindo os resultados da pesquisa
- 17:38 - Testando buscas por nome e parte do nome
- 18:46 - Como funcionam os caracteres curinga na busca
- 20:48 - Limitações da busca com acentos
- 21:01 - Revisando as funções de listagem e busca
- 21:56 - Redes sociais do Curso em Vídeo
- 22:33 - Resumo da aula e próximos passos

---

## Perguntas:

- Como usar o **SELECT SQL** em **Python**?
- Como **garantir** mais **segurança** ao usar **SELECT**?
- Como **listar** **todos** os **registros** de uma tabela?
- Como **realizar** uma **busca de dados** em uma tabela?

--- 

## Fase 20 - CRUD com SQLite em Python - Parte 3

### Banco de Dados: cadastro.db

```mermaid
erDiagram
    pessoas {
        INTEGER cod
        TEXT nome
        REAL altura
    }
```