class Block:
    def __init__(self):

        # inicia valores do bloco
        self.valid = False
        self.tag = None
        self.fifo_time = 0
        self.lru_time = 0

    # IN: BLOCO NA CACHE
    def carrega(self, tag, toto):
        self.valid = True
        self.tag = tag
        self.fifo_time = toto
        self.lru_time = toto

    # INFO LRU
    def accesso_bloco(self, toto):
        self.lru_time = toto

    # RESET NO BLOCO
    def reset(self):

        self.valid = False
        self.tag = None
        self.fifo_time = 0
        self.lru_time = 0

    def __str__(self):

        return (
            f"VALID={self.valid} "
            f"TAG={self.tag} "
            f"FIFO={self.fifo_time} "
            f"LRU={self.lru_time}"
        )


