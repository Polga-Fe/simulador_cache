# classifica os misses (3C's)
import random


def rand(blocks):
    return random.choice(blocks)


def fifo(blocks):
    return min(blocks, key=lambda block: block.fifo_time)


def lru(blocks):
    return min(blocks, key=lambda block: block.lru_time)


def choose_victim(blocks, policy):

    policy = policy.upper()

    if policy == "F":
        return fifo(blocks)

    elif policy == "L":
        return lru(blocks)

    elif policy == "R":
        return rand(blocks)

    raise ValueError(f"Política inválida: {policy}")
