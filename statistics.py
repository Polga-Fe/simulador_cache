# ESTATISTICAS DE HIT, MISS, RATIO
## FAZER A SEPARACAO DOS TIPOS DE MISSES


class Estatisticas:
    def __init__(self):
        self.acessos = 0
        self.hits = 0
        self.misses = 0
        ######################################################################################################
        ############################################## faltandoo #############################################
        ######################################################################################################
        self.mcompulsorios = 0
        self.mcapacidade = 0
        self.mconflito = 0

    def hit(self):
        self.acessos += 1
        self.hits += 1

    def miss(self):
        self.acessos += 1
        self.misses += 1

    def hitRatio(self):
        if self.acessos == 0:
            return 0
        return self.hits / self.acessos

    def missRatio(self):
        if self.acessos == 0:
            return 0
        return self.misses / self.acessos

    def sumario(self, flag):
        if flag == 1:
            print("\n\n=== === CACHE STTS === ===\n\n")
            print(f"TOTAL DE ACESSOS: {self.acessos}")
            print(f"TOTAL DE HITS   : {self.hits}")
            print(f"TOTAL DE MISSES : {self.misses}")
            print(f"TAXA DE HITS    : {self.hitRatio():.4f}")
            print(f"TAXA DE MISSES  : {self.missRatio():.4f}")
            print(f"TX MISSES COMPULSORIOS : EM DESENVOLVIMENTO {0}")
            print(f"TX MISSES CAPACIDADE : EM DESENVOLVIMENTO {0}")
            print(f"TX MISSES CONFLITO : EM DESENVOLVIMENTO {0}")
        else:
            print("ueeitiii")
            pass
            # print(f'{self.acessos} {self.hitRatio():.4f} {self.missRatio():.4f} {} {} {} {} {}')
