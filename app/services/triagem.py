def identificar_perfil(resposta):
    resposta = resposta.strip().lower()

    if resposta in ["1", "pf", "pessoa física", "pessoa fisica", "cpf"]:
        return "PF"

    elif resposta in ["2", "pj", "pessoa jurídica", "pessoa juridica", "cnpj"]:
        return "PJ"

    return None


def identificar_tipo_pj(resposta):
    resposta = resposta.strip().lower()

    if resposta in ["1", "clínica", "clinica"]:
        return "CLINICA"

    elif resposta in ["2", "evento"]:
        return "EVENTO"

    return None


#- strip() remove espaços desnecessários no início e no final.
# - lower() transforma o texto em letras minúsculas.
# - if e elif verificam as possibilidades.
# - return devolve o resultado para quem chamou a função.
# - None indica que a resposta não corresponde a nenhuma opção válida.