

print("--- CONVERSOR DE MOEDAS ---")

# Dados fixos do exercício
TAXA_DOLAR = 5.20
TAXA_EURO = 6.15

try:
    # Solicita o valor em reais
    valor_reais = float(input("Digite o valor em R$: "))

    # Faz os cálculos
    # Para converter Real -> Moeda Estrangeira, dividimos pela taxa
    valor_dolar = valor_reais / TAXA_DOLAR
    valor_euro = valor_reais / TAXA_EURO

    # Exibe os resultados arredondando para 2 casas (.2f)
    print(f"\nCom R$ {valor_reais:.2f} você compra:")
    print(f"💵 Dólares: US$ {valor_dolar:.2f}")
    print(f"💶 Euros:   €   {valor_euro:.2f}")

except ValueError:
    print("⚠️ Erro: Digite um valor numérico válido.")