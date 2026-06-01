# recebe linha de comando, valida e retorna parametros

import sys

BIN = [0, 1]
POLICY = ["R", "L", "F"]


# cache_simulator nsets bsize assoc repl flag file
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
