# Entrada de dados do usuário
nome = input("Digite o seu nome: ")
idade = int(input("Digite a sua idade: "))
altura = float(input("Digite a sua altura em metros (ex: 1.75): "))
peso = float(input("Digite o seu peso em kg (ex: 70.5): "))

# Cálculo do IMC (Índice de Massa Corporal)
imc = peso / (altura ** 2)

# Análise do IMC para definir a situação
if imc < 18.5:
    situacao = "Magro"
elif 18.5 <= imc < 25:
    situacao = "OK"
else:
    situacao = "Gordo"

# Saída de dados formatada
print("-" * 30)
print(f"Relatório para: {nome}")
print(f"Idade: {idade} anos")
print(f"Altura: {altura:.2f}m")
print(f"Peso: {peso:.1f}kg")
print(f"IMC: {imc:.2f}")
print(f"Situação: {situacao}")
print("-" * 30)