
print(" LOJA DE ROUPAS ")

# 1. Definindo os dados fixos do exercício
produto = "Camiseta"
preco_original = 50.00
desconto_porcentagem = 20



valor_desconto = preco_original * (desconto_porcentagem / 100)

preco_final = preco_original - valor_desconto


print(f"Produto: {produto}")
print(f"Preço Original:    R$ {preco_original:.2f}")
print(f"Desconto Aplicado: {desconto_porcentagem}%")
print("-" * 30)
print(f"Valor economizado: R$ {valor_desconto:.2f}")
print(f"PREÇO FINAL:       R$ {preco_final:.2f}")