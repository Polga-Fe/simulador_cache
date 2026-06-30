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

