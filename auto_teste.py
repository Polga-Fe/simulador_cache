
from main import main
import sys

testes = {
    'teste_0': "cache_simulator 32 4 1 R 1 ARCH_TESTE/bin_1000.bin",
    'teste_1': "cache_simulator 128 2 4 R 1 ARCH_TESTE/bin_1000.bin",
    'teste_2': "cache_simulator 16 2 8 R 1 ARCH_TESTE/bin_10000.bin",
    'teste_3': "cache_simulator 512 8 2 R 1 ARCH_TESTE/vortex.in.sem.persons.bin",
    'teste_4': "cache_simulator 1 4 32 R 1 ARCH_TESTE/vortex.in.sem.persons.bin",
    'teste_5': "cache_simulator 2 1 8 R 1 ARCH_TESTE/bin_100.bin",
    'teste_6': "cache_simulator 2 1 8 L 1 ARCH_TESTE/bin_100.bin",
    'teste_7': "cache_simulator 2 1 8 F 1 ARCH_TESTE/bin_100.bin",
    'teste_8': "cache_simulator 1 4 32 R 1 ARCH_TESTE/vortex.in.sem.persons.bin",
    'teste_9': "cache_simulator 1 4 32 L 1 ARCH_TESTE/vortex.in.sem.persons.bin",
    'teste_10': "cache_simulator 1 4 32 F 1 ARCH_TESTE/vortex.in.sem.persons.bin"
    }


for nome, teste in testes.items():
    print(f'\n{nome}:')
    
    sys.argv = teste.split()

    main()
