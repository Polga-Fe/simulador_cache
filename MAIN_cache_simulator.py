# CONTROLE GERAL

from addr_parser import print_address_parts, split_addr
from cache import Cache

# from cache import access
from file_reader import read_file
from parse_arguments import parse_arguments


# funcao principal
def main():
    # recebe e valida os argumentos
    config = parse_arguments()

    # leitura do arquivo e escrita de enderecos
    enderecos = read_file(config["file"])

    cache = Cache(
        config["nsets"], config["bsize"], config["assoc"], config["replacement"]
    )

    cache.run(enderecos)

    cache.print_statistics()


if __name__ == "__main__":
    main()
