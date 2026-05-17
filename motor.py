VALOR_HORA_BASE = 35.0
TETO_HORA = 80.0

def calcular(horas_captura: float, horas_edicao: float, nivel: int, 
             distancia: str, urgencia: bool, trabalho_chato: bool) -> float:
    
    valor_hora = VALOR_HORA_BASE
    fator_nivel = 1 + ((nivel - 5) * 0.1)
    valor_hora *= fator_nivel

    if distancia == "M":
        valor_hora *= 1.15
    elif distancia == "G":
        valor_hora *= 1.30

    if urgencia:
        valor_hora *= 1.25

    if trabalho_chato:
        valor_hora *= 1.25

    valor_hora_captura = valor_hora * (1 + 2/3)
    total = (horas_captura * valor_hora_captura) + (horas_edicao * valor_hora)
    teto = (horas_captura + horas_edicao) * TETO_HORA

    return round(min(total, teto), 2)