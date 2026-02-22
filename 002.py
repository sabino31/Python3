### Exemplo de Código Interativo:

# Entrada de dados manual
# Usamos input() para ler o que você digita no teclado
nome = input("Digite o seu nome: ")
idade = int(input("Digite a sua idade: "))
altura = float(input("Digite a sua altura (use ponto, ex: 1.75): "))

# Formatação usando f-strings
saida_formatada = f"Nome: {nome}, Idade: {idade}, Altura: {altura:.2f}m"

# Exibir a saída formatada
print("-" * 30) # Linha separadora
print(saida_formatada)