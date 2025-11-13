#calculadora escolar

# --- dados iniciais ---
# definr as tres notas do aluno
nota1 = 7.5
nota2 = 8.0
nota3 = 6.5

# --- calculo da media ---
# Somando aas notas e divide pela quantidade de notas (que é 3)
soma_das_notas = nota1 + nota2 + nota3
media = soma_das_notas / 3

# --- Exibição dos Resultados ---
# Mostra as notas e a média final de fornma organizada

print("--- Calculadora de Média Escolar ---")
print(f"Nota 1: {nota1:.1f}")
print(f"Nota 2: {nota2:.1f}")
print(f"Nota 3: {nota3:.1f}")
print("----------------------------------")
print(f"Média Final: {media:.2f}")

# exmplo basicao de if/else para mostrar se o aluno passou

if media >= 7.0:
    print("Situação: Aprovado!")
else:
    print("Situação: Precisa estudar mais.")