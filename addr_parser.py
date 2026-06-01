# DIVISAO DO ENDERECO
# IN : 32B
# OUT: TAG | IDX | OFFS

from utils import log_two_int


# calcula
def calculate_bits(nsets, bsize):
    idx = log_two_int(nsets)
    off = log_two_int(bsize)
    tag = 32 - idx - off

    return {"index": idx, "offset": off, "tag": tag}


# # extrai
def split_addr(addr, nsets, bsize):
    bits = calculate_bits(nsets, bsize)

    b_idx = bits["index"]
    b_ofs = bits["offset"]

    # separar endereco com a quantidade
    # opcao 1: transformar valor para string e cortar
    # opcao 2 : parrar addr para temp e ir cortando os valores

    off_mask = (1 << b_ofs) - 1
    off = addr & off_mask

    idx_mask = (1 << b_idx) - 1
    idx = (addr >> b_ofs) & idx_mask

    tag = addr >> (b_ofs + b_idx)

    return {"offset": off, "index": idx, "tag": tag}


def print_address_parts(info):
    print(f"TAG={info['tag']} | INDEX={info['index']} | OFFSET={info['offset']}")
