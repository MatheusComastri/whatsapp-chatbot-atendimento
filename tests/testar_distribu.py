from app.services.distribuicao import distribuir_atendimento

# funcionarios cadastrados 
atendentes_pf = ["Ana", "Julia"]

atendentes_pj = ["Claudio", "Patrick"]


# Teste 1: Cliente PF
resultado = distribuir_atendimento(
    "PF", atendentes_pf, atendentes_pj
)
print("Teste 1 - PF:", resultado)


# Teste 2: Cliente PJ
resultado = distribuir_atendimento(
    "PJ", atendentes_pf, atendentes_pj
)
print("Teste 2 - PJ:", resultado)


# Teste 3: Sem atendentes PF
resultado = distribuir_atendimento(
    "PF", [], atendentes_pj
)
print("Teste 3 - PF sem atendentes PF:", resultado)


# Teste 4: Sem atendentes PJ
resultado = distribuir_atendimento(
    "PJ", atendentes_pf, []
)
print("Teste 4 - PJ sem atendentes PJ:", resultado)


# Teste 5: Sem nenhum funcionário
resultado = distribuir_atendimento(
    "PF", [], []
)
print("Teste 5 - Sem funcionários:", resultado)