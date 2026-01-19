

print("RELATÓRIO DE VIAGEM")

# 1. Dados fornecidos pelo exercício
distancia_km = 300
litros_gastos = 25

# 2. Cálculo do consumo (Distância dividido por Litros)
consumo_medio = distancia_km / litros_gastos

# 3. Exibindo os resultados
print(f"Distância percorrida: {distancia_km} km")
print(f"Combustível gasto:    {litros_gastos} litros")
print("-" * 30)
print(f"Consumo Médio:        {consumo_medio:.2f} km/l")