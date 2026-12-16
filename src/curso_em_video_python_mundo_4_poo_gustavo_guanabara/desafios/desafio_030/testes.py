import hashlib

# Este código gera e exibe o hash SHA-256 da palavra "Gafanhoto".

# hashlib é a biblioteca usada para calcular hashes criptográficos.

# texto.encode("utf-8") converte o texto em uma sequência de bytes
# exigida pelo algoritmo.
# hashlib.sha256(cod) calcula o SHA-256.

# .hexdigest() retorna o resultado em uma string hexadecimal.

# print(hash) mostra o hash no terminal.

# O resultado é determinístico: cada vez que o código executa,
# a mesma entrada produzirá o mesmo hash.
# Porém, este hash é apenas uma variável local e não modifica o objeto original.

# SHA = Secure Hash Algorithm
texto = "Gafanhoto"
cod = texto.encode("utf-8")
hash = hashlib.sha256(cod).hexdigest()

print(hash)
