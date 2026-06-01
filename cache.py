# cache.py

from statistics import Statistics

from addr_parser import split_addr
from replacement import choose_victim
from set_cache import CacheSet


class Cache:
    def __init__(self, nsets, bsize, assoc, replacement):

        self.nsets = nsets
        self.bsize = bsize
        self.assoc = assoc

        self.replacement = replacement
        self.clock = 0
        self.stats = Statistics()
        self.sets = [CacheSet(assoc) for _ in range(nsets)]

    def access(self, addr):
        self.clock += 1
        info = split_addr(addr, self.nsets, self.bsize)

        tag = info["tag"]
        index = info["index"]
        current_set = self.sets[index]

        # HIT
        block = current_set.find_block(tag)

        if block is not None:
            self.stats.hit()
            block.access(self.clock)
            return True

        # MISS
        self.stats.miss()

        empty_block = current_set.find_empty_block()

        # bloco livre
        if empty_block is not None:
            empty_block.load(tag, self.clock)
            return False

        # substituição
        victim = choose_victim(current_set.blocks, self.replacement)
        victim.load(tag, self.clock)
        return False

    def run(self, enderecos):
        for addr in enderecos:
            self.access(addr)

    def print_cache(self):
        print()
        print("===== CACHE =====")
        for i, cache_set in enumerate(self.sets):
            print()
            print(f"SET {i}")
            cache_set.print_set()

    def print_statistics(self):
        self.stats.sumario()
