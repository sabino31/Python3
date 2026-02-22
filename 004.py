# Entrada dos preços dos itens (definidos pelo usuário)
hamburguer = float(input("Digite o preço do hambúrguer: R$ "))
batata_frita = float(input("Digite o preço da batata frita: R$ "))
refrigerante = float(input("Digite o preço do refrigerante: R$ "))

print("-" * 30)

# Entrada das quantidades
quantidade_hamburguer = int(input("Quantidade de hambúrgueres: "))
quantidade_batata = int(input("Quantidade de batatas fritas: "))
quantidade_refrigerante = int(input("Quantidade de refrigerantes: "))

# Cálculo do preço total
preco_total = (hamburguer * quantidade_hamburguer) + \
              (batata_frita * quantidade_batata) + \
              (refrigerante * quantidade_refrigerante)

# Formatação para aparecer com duas casas decimais e vírgula
# :.2f força duas casas decimais
# .replace('.', ',') troca o ponto decimal por vírgula
preco_formatado = f"{preco_total:.2f}".replace('.', ',')

print("-" * 30)
print(f"O preço total do seu pedido é: R$ {preco_formatado}")