from block import Block


class CacheSet:
    def __init__(self, assoc):
        self.assoc = assoc
        self.blocks = [Block() for _ in range(assoc)]

    # Procura HIT.
    def find_block(self, tag):
        for bloco in self.blocks:
            if bloco.valid and bloco.tag == tag:
                return bloco
        return None

    # Procura bloco livre
    def find_empty_block(self):
        for bloco in self.blocks:
            if not bloco.valid:
                return bloco
        return None

    # verificar se cache esta cheia
    def is_full(self):
        return self.find_empty_block() is None

    def print_set(self):
        for i, bloco in enumerate(self.blocks):
            print(f"Way {i}: {bloco}")


# cache_set = CacheSet(2)

# print("Estado inicial")

# cache_set.print_set()

# cache_set.blocks[0].load(tag=5, current_time=1)
# cache_set.blocks[1].load(tag=5, current_time=1)

# cache_set.print_set()

# -- miss
# result = cache_set.find_block(6)
# -- hit
# result = cache_set.find_block(6)

# print(result)
