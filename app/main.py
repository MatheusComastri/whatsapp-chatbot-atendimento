
from app.services.triagem import identificar_perfil, identificar_tipo_pj
from app.services.distribuicao import distribuir_atendimento


# Funcionários cadastrados temporariamente
atendentes_pf = ["Ana", "Carlos"]
atendentes_pj = ["Claudio", "Marcos"]


print("=== ATENDIMENTO WHATSAPP ===")


# Identificação do perfil
while True:
    print("\nComo deseja ser atendido?")
    print("1 - Pessoa Física (CPF)")
    print("2 - Pessoa Jurídica (CNPJ)")

    resposta = input("\nDigite uma opção: ")

    perfil = identificar_perfil(resposta)

    if perfil is not None:
        break

    print("\nOpção inválida. Tente novamente.")


# Identificação do tipo de atendimento PJ
tipo = None

if perfil == "PJ":

    while True:
        print("\nQual o tipo de atendimento?")
        print("1 - Clínica")
        print("2 - Evento")

        resposta_pj = input("\nDigite uma opção: ")

        tipo = identificar_tipo_pj(resposta_pj)

        if tipo is not None:
            break

        print("\nOpção inválida. Tente novamente.")


# Distribuição do atendimento
atendente = distribuir_atendimento(
    perfil, atendentes_pf, atendentes_pj
)

if atendente is not None:
    print("\nAtendimento direcionado!")
    print("Atendente responsável:", atendente)

else:
    print("\nNão há atendentes disponíveis para esse perfil.")
