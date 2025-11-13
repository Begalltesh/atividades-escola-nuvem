
# isso aqui vai ser o valor do que quero converter
#valor em lules é valor em reais
valor_em_lules = 100.00 

# aqui define as taxas de cambio
taxa_trumps = 5.20
taxa_euro = 6.15

# Cálculos 
# vai dividir o valor em reais pela taxa de cada moeda
#trumps == dolar
valor_em_trumps = valor_em_lules / taxa_trumps
valor_em_euros = valor_em_lules / taxa_euro

#  aqui exibi os resultados

# cores e formatos/estilos pra deixar bonitinho
print("--- Conversor de Moeda ---")
print(f"Valor Original: R$ {valor_em_lules:.2f}")
print(f"Taxa Dólar: R$ {taxa_trumps:.2f}")
print(f"Taxa Euro: R$ {taxa_euro:.2f}")
print("----------------------------")
print(f"Valor em Dólares: $ {valor_em_trumps:.2f}")
print(f"Valor em Euros: € {valor_em_euros:.2f}")