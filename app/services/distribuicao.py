import random


def distribuir_atendimento(perfil, atendentes_pf, atendentes_pj):

    if perfil == "PF":

        if len(atendentes_pf) > 0:
            return random.choice(atendentes_pf)

        elif len(atendentes_pj) > 0:
            return random.choice(atendentes_pj)

    elif perfil == "PJ":

        if len(atendentes_pj) > 0:
            return random.choice(atendentes_pj)

    return None