# 2. calculadora de Desconto

# --- dados iniciais ---
nome_produto = "Camiseta"
preco_original = 50.00
percentual_desconto = 20 # aqui é a porcentagem

# --- Cálculos ---
# calcula o valor do desconto com matematicazinha basica
valor_desconto = preco_original * (percentual_desconto / 100)

# e aqui o preço final subtraindo o desconto do original
preco_final = preco_original - valor_desconto

# --- exibicao dos resultados ---
# mostra todos os detalhes da compra

print("--- Calculadora de Desconto ---")
print(f"Produto: {nome_produto}")
print(f"Preço Original: R$ {preco_original:.2f}")
print(f"Desconto: {percentual_desconto}%")
print("-------------------------------")
print(f"Valor do Desconto: R$ {valor_desconto:.2f}")
print(f"Preço Final: R$ {preco_final:.2f}")