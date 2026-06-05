# ESTATISTICAS DE HIT, MISS, RATIO
## FAZER A SEPARACAO DOS TIPOS DE MISSES
import block


class Estatisticas:
    def __init__(self):
        self.acessos = 0
        self.hits = 0
        self.misses = 0
        ######################################################################################################
        ############################################## faltandoo #############################################
        ######################################################################################################
        #  blocuo = block.Block()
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

    def capRatio(self):
        # adicionar um contador , toda vez que bit de validade virar ja tem algo
        pass

    def compRatio(self):
        if self.acessos == 0:
            return 0
        # if blocuo.valid == 0:
        #     mcap += 1
        # return mcap

    def confRatio(self):
        pass

    def sumario(self, flag):
        if flag == 1:
            print("\n\n=== === CACHE STTS === ===\n\n")
            print(f"TOTAL DE ACESSOS: {self.acessos}")
            print(f"TOTAL DE HITS   : {self.hits}")
            print(f"TOTAL DE MISSES : {self.misses}")
            print(f"TAXA DE HITS    : {self.hitRatio():.4f}")
            print(f"TAXA DE MISSES  : {self.missRatio():.4f}")
            print(f"TX MISSES COMPULSORIOS : {0}")
            print(f"TX MISSES CAPACIDADE : {0}")  # {self.capRatio():.4f}")
            print(f"TX MISSES CONFLITO : {0}")  # {self.confRatio():.4f}")
        else:
            # acessos || txHit || txMiss || txCompulsorio || txCapacidade || txConflito
            print(
                f"{self.acessos} {self.hitRatio():.4f} {self.missRatio():.4f} {0} {0} {0}"
            )
