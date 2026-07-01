# CONTROLE GERAL

from cache import Cache

# from cache import access
from parse import checagem


def read_file(filename):
    # entrada 32B -- ler 4B por vez

    # LEITURA DE BINARIO
    addrs = []

    try:
        with open(filename, "rb") as file:
            while True:
                bytes_read = file.read(4)
                if not bytes_read:
                    break

                # interpretando em BigEndian:
                addr = int.from_bytes(bytes_read, byteorder="big")
                addrs.append(addr)

        return addrs

    except FileNotFoundError:
        print(f"Error: archive {filename} não encontrado.")
        return []

    except Exception as error:
        print(f"error to read : {error}")
        return []


# DEBBUGING
def print_addr(addrs):
    for address in addrs:
        print(f"0x{address:08x}")


# funcao principal
def main():
    # recebe e valida os argumentos
    config = checagem()

    # leitura do arquivo e escrita de enderecos
    enderecos = read_file(config["file"])

    # cache recee os paraetros de entrada e executa os addr
    cache = Cache(
        config["nsets"],
        config["bsize"],
        config["assoc"],
        config["flag_out"],
        config["replacement"],
    )
    cache.run(enderecos)

    # saida descrita portus
    cache.print_statistics(config["flag_out"])

    return cache.stats

if __name__ == "__main__":
    main()
