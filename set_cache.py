from block import Block


class CacheSet:
    def __init__(self, assoc):
        self.assoc = assoc
        self.blocks = [Block() for _ in range(assoc)]

    # Procura HIT.
    def find_bloco(self, tag):
        for bloco in self.blocks:
            if bloco.valid and bloco.tag == tag:
                return bloco
        return None

    # Procura bloco livre
    def find_blocos_vazios(self):
        for bloco in self.blocks:
            if not bloco.valid:
                return bloco
        return None

    # verificar se cache esta cheia
    def ta_chei(self):
        return self.find_blocos_vazios() is None

