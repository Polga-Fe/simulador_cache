# recebe linha de comando, valida e retorna parametros
# # DIVISAO DO ENDERECO
# IN : 32B
# OUT: TAG | IDX | OFFS

import sys

from utils import log_two_int

BIN = [0, 1]
POLICY = ["R", "L", "F"]


# cache_simulator nsets bsize assoc repl flag file
# valida entradas
def parse_arguments():
    if len(sys.argv) != 7:
        print(
            "Uso: \n"
            "cache_simulator "
            "<nsets> "
            "<bsize> "
            "<nsets> "
            "<assoc> "
            "<flag_out> "
            "filename.bin "
        )

        sys.exit(1)

    try:
        nsets = int(sys.argv[1])
        bsize = int(sys.argv[2])
        assoc = int(sys.argv[3])

        replacement = sys.argv[4].upper()

        flag_out = int(sys.argv[5])

        filename = sys.argv[6]

    except ValueError:
        print("Error: numeric nons wrong")
        sys.exit(1)

        # validaciones
    if nsets <= 0:
        print("error : nsets need to be > 0")
        sys.exit(1)

    if bsize <= 0:
        print("error : bsize need to be > 0")
        sys.exit(1)

    if assoc <= 0:
        print("error : assoc need to be > 0")
        sys.exit(1)

    if replacement not in POLICY:
        print(
            "error : politica invalida\ntente usar: \nR = RANDOM\nF = FIFO\nL = LRU\n"
        )
        sys.exit(1)

    if flag_out not in BIN:
        print("error : FLAG need to be 0 or 1")
        sys.exit(1)

    return {
        "nsets": nsets,
        "bsize": bsize,
        "assoc": assoc,
        "replacement": replacement,
        "flag_out": flag_out,
        "file": filename,
    }


# calcula
def calculate_bits(nsets, bsize):
    idx = log_two_int(nsets)
    off = log_two_int(bsize)
    tag = 32 - idx - off

    return {"index": idx, "offset": off, "tag": tag}


# extrai
def split_addr(addr, nsets, bsize):
    bits = calculate_bits(nsets, bsize)

    b_idx = bits["index"]
    b_ofs = bits["offset"]

    # separar endereco com a quantidade
    # opcao 1: transformar valor para string e cortar
    # opcao 2 : parrar addr para temp e ir cortando os valores
    # option definitive: utilizar mascaras (1 << tamanho_deslocamento) -1 = inverter

    off_mask = (1 << b_ofs) - 1
    off = addr & off_mask

    idx_mask = (1 << b_idx) - 1
    idx = (addr >> b_ofs) & idx_mask

    tag = addr >> (b_ofs + b_idx)

    return {"offset": off, "index": idx, "tag": tag}
