a = 0  # Inicializa a variável 'a' com o valor zero

# Inicia um laço que vai repetir o bloco de código 30 vezes (i de 0 a 29)
for i in range(30):

    # Verifica se o resto da divisão de 'a' por 2 é zero (ou seja, se 'a' é par)
    if a % 2 == 0:
        a += 1  # Incrementa 'a' em 1 unidade
        continue  # Interrompe a iteração atual e volta para o início do laço 'for'

    # Se 'a' não for par, o código segue para este bloco
    else:
        # Verifica se 'a' é divisível por 5 (resto da divisão igual a zero)
        if a % 5 == 0:
            break  # Encerra completamente o laço 'for' imediatamente

        # Se 'a' não for divisível por 5, executa este bloco
        else:
            a += 3  # Incrementa 'a' em 3 unidades

# Exibe o valor final de 'a' no console após a saída do laço
print(a)