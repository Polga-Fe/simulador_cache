# block.py


class Block:
    def __init__(self):

        # inicia valores do bloco
        self.valid = False
        self.tag = None
        self.fifo_time = 0
        self.lru_time = 0

    # IN: BLOCO NA CACHE
    def load(self, tag, current_time):

        self.valid = True
        self.tag = tag
        self.fifo_time = current_time
        self.lru_time = current_time

    # INFO LRU
    def access(self, current_time):
        self.lru_time = current_time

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


# block = Block()

# print(block)

# block.load(tag=10, current_time=5)

# print(block)

# block.access(6)

# print(block)
