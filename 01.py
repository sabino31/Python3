#Passo 1: Solicite ao usuário que insira um número inteiro:
numero_inteiro = int(input("Digite um número inteiro: "))

#Passo 2: Solicite ao usuário que insira um número de ponto flutuante:
numero_flutuante = float(input("Digite um número de ponto flutuante: "))

#Passo 3: Solicite ao usuário que insira o valor booleano True ou False:
valor_booleano = input("Digite um valor booleano (True ou False): ")

#Passo 4: Converta os valores fornecidos pelo usuário para os tipos corretos (int, float e bool):
valor_booleano = valor_booleano.lower()  # Converte para minúsculas para garantir que seja reconhecido como booleano
valor_booleano = valor_booleano == "true"  # Converte para tipo bool

#Passo 5: Exiba os valores convertidos ao usuário de forma formatada, mostrando o tipo de cada valor:
print("\nValores convertidos:")
print(f"- Número inteiro: {numero_inteiro} (tipo: {type(numero_inteiro).__name__})")
print(f"- Número de ponto flutuante: {numero_flutuante} (tipo: {type(numero_flutuante).__name__})")
print(f"- Valor booleano: {valor_booleano} (tipo: {type(valor_booleano).__name__})")