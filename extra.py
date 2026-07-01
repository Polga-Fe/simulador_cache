def conversao(val: float):
    # 0: F -> T || 1: T -> F
    return 1 / val


# Tmam: Tempo Medio de Acesso a Memoria
def Tmam(tmpAcerto: int, txMiss: float, penFalta: int):
    return tmpAcerto + txMiss * penFalta

# CPM:
def Rcpm(txMiss: float, penFalta: int):
    return txMiss * penFalta

# CPIreal :
def Rcpi(cpi: float, Rcpm):
    return cpi + Rcpm

# Tcpu: Tempo de Processador
def Tcpu(instrucoes: int, Rcpi, tempo: int):
    return Rcpi * instrucoes * tempo
