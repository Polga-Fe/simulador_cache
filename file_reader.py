# abrir | ler 4B por turno | Conversao BIG-LITTLE | return addr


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


#     # LEITURA TXT DEBUGGING
#     addrs = []

#     try:
#         with open(filename, "r") as file:
#             for line in file:
#                 line = line.strip()

#                 if not line:
#                     continue

#                 addr = int(line)
#                 addrs.append(addr)

#             return addrs

#     except FileNotFoundError:
#         print(f"Error: archive {filename} não encontrado.")
#         return []

#     except Exception as error:
#         print(f"error to read : {error}")
#         return []


# # DEBBUGING
# def print_addr(addrs):
#     for address in addrs:
#         print(f"0x{address:08x}")
