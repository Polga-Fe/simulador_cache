# ESTATISTICAS DE HIT, MISS, RATIO
## FAZER A SEPARACAO DOS TIPOS DE MISSES


class Estatisticas:
    def __init__(self):
        self.acessos = 0
        self.hits = 0
        self.misses = 0
        self.mcompulsorio = 0
        self.mcapacidade = 0
        self.mconflito = 0

    def hit(self):
        self.acessos += 1
        self.hits += 1

    def miss(self):
        self.acessos += 1
        self.misses += 1

    def miss_compulsorio(self):
        self.mcompulsorio += 1

    def miss_capacidade(self):
        self.mcapacidade += 1

    def miss_conflito(self):
        self.mconflito += 1

    def hitRatio(self):
        if self.acessos == 0:
            return 0
        return self.hits / self.acessos

    def missRatio(self):
        if self.acessos == 0:
            return 0
        return self.misses / self.acessos

    def capRatio(self):
        if self.misses == 0:
            return 0
        return self.mcapacidade / self.misses

    def compRatio(self):
        if self.misses == 0:
            return 0
        return self.mcompulsorio / self.misses  
        
    def confRatio(self):
        if self.misses == 0:
            return 0
        return self.mconflito / self.misses

    def sumario(self, flag):
        if flag == 0:
            print("\n\n=== === CACHE STTS === ===\n\n")
            print(f"TOTAL DE ACESSOS: {self.acessos}")
            print(f"TOTAL DE HITS   : {self.hits}")
            print(f"TOTAL DE MISSES : {self.misses}")
            print(f"TAXA DE HITS    : {self.hitRatio():.4f}")
            print(f"TAXA DE MISSES  : {self.missRatio():.4f}")
            print(f"TX MISSES COMPULSORIOS : {self.compRatio():.4f}")
            print(f"TX MISSES CAPACIDADE : {self.capRatio():.4f}")
            print(f"TX MISSES CONFLITO : {self.confRatio():.4f}")
        else:
            # acessos || txHit || txMiss || txCompulsorio || txCapacidade || txConflito
            print(
                f"{self.acessos} {self.hitRatio():.4f} {self.missRatio():.4f} {self.compRatio():.4f} {self.capRatio():.4f} {self.confRatio():.4f}"
            )


    ###################### extra ######################
    def as_dict(self):
        return {
            "acessos": self.acessos,
            "hits": self.hits,
            "misses": self.misses,
            "hit_ratio": self.hitRatio(),
            "miss_ratio": self.missRatio(),
            "comp_ratio": self.compRatio(),
            "cap_ratio": self.capRatio(),
            "conf_ratio": self.confRatio(),
        }