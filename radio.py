def localizar(faixas, codigo):
    """Recebe o código exato. Devolva o registro ou None."""
    for f in faixas:
        if codigo == f["codigo"]:
            return f
    return None


def minutos_restantes(faixas):
    """O número atual do painel está errado. Corrija o cálculo."""
    total = 0
    if len(faixas) > 0:
        for f in faixas:
            if f["tocada"] == False:
                total += f["minutos"]
    return total


def registrar(faixas, texto):
    """Recebe o texto digitado. Devolva vazio, inexistente, repetida ou ok."""
    
    return "pendente"


# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
#
# 2. Total após o primeiro envio e motivo:
#
# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
#
