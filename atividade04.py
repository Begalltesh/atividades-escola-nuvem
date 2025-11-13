#calculadora de combustivel

# --- Dados Iniciais ---
distancia_percorrida_km = 300.0
combustivel_gasto_litros = 25.0

# --- calculo do consumo ---
# parte que divide a distancia pelo total de combustivel gasto
consumo_medio_kml = distancia_percorrida_km / combustivel_gasto_litros

# --- exibe os rsultados ---
# aqui fica a mosstra os detalhes da viagem e o consumo medio

print("--- Consumo de Combustível ---")
print(f"Distância Percorrida: {distancia_percorrida_km:.1f} km")
print(f"Combustível Gasto: {combustivel_gasto_litros:.1f} litros")
print("--------------------------------")
print(f"Consumo Médio: {consumo_medio_kml:.2f} km/l")