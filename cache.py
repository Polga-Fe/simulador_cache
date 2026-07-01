# cache.py

from estatistics import Estatisticas
from parse import split_addr
from politicy import choose_politicy
from set_cache import CacheSet


class Cache:
    def __init__(self, nsets, bsize, assoc, flag, politicy):

        self.nsets = nsets
        self.bsize = bsize
        self.assoc = assoc
        self.flag = flag

        self.politicy = politicy
        self.toto = 0
        self.stats = Estatisticas()
        self.sets = [CacheSet(assoc) for _ in range(nsets)]

        self.tamanhoTotal = nsets * assoc
        self.blocos_ocupados = 0
        self.vistos = set()

    def accesso_cache(self, addr):
        self.toto += 1
        info = split_addr(addr, self.nsets, self.bsize)

        tag = info["tag"]
        index = info["index"]
        current_set = self.sets[index]

        # HIT
        block = current_set.find_bloco(tag)

        if block is not None:
            self.stats.hit()
            block.accesso_bloco(self.toto)
            return True

        # MISS
        self.stats.miss()
        bloco_vazio = current_set.find_blocos_vazios()

        # miss compulsorio
        # como verificar se foi prim acess?  confirando se ha conteudo ali dentro, checando info?
        if bloco_vazio is not None:
            self.stats.miss_compulsorio()
            bloco_vazio.carrega(tag, self.toto)
            self.blocos_ocupados += 1
            return False
        
        # if tag not in self.vistos:
        #     self.stats.miss_compulsorio()
        #     self.vistos.add(tag)

        # miss conflito
        # quando um elemento ja ocupa o bloco
        elif self.blocos_ocupados < self.tamanhoTotal:
            self.stats.miss_conflito()
        # miss capacidade
        # quando ta cheio.. a entrada ja recebe o tamanho da cache, da pra fazer um contador e quando bater o tamanho da cache, deu miss
        else:
            self.stats.miss_capacidade()

        # substituição
        politicy = choose_politicy(current_set.blocks, self.politicy)
        politicy.carrega(tag, self.toto)
        return False

    def run(self, enderecos):
        for addr in enderecos:
            self.accesso_cache(addr)

    def print_cache(self):
        print()
        print("===== CACHE =====")
        for i, cache_set in enumerate(self.sets):
            print()
            print(f"SET {i}")
            cache_set.print_set()

    def print_statistics(self, flag):
        self.stats.sumario(flag)
