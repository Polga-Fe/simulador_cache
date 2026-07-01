
from main import main
from extra import conversao, Tmam, Rcpi, Rcpm, Tcpu
import sys

resultados = []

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

# valores convencionais
freq = 1e6              # 1MHZ
cpi = 1.5               # cpi base
penFalta = 25           # penalidade de falta (ciclos)
hitTime = 1             # tempo de acerto (ciclos)

for nome, teste in testes.items():
    print(f'\n{nome}')
    sys.argv = teste.split()

    stats = main()

    tmam = Tmam(hitTime, stats.missRatio(), penFalta)
    rcpm = Rcpm(stats.missRatio(), penFalta)
    rcpi = Rcpi(cpi, rcpm)
    tcpu = Tcpu(stats.acessos, rcpi, conversao(freq))

    resultados.append({
        "teste": nome,
        "acessos": stats.acessos,
        "hit": stats.hitRatio(),
        "miss": stats.missRatio(),
        "tmam": tmam,
        "rcpi": rcpi,
        "tcpu": tcpu
    })

print("\n===== TABELA COMPARATIVA =====\n")

print(f"{'Teste':<10} {'Acessos':<10} {'Hit':<10} {'Miss':<10} {'TMAM':<10} {'CPI':<10} {'TCPU':<10}")

for r in resultados:
    print(
        f"{r['teste']:<10} "
        f"{r['acessos']:<10} "
        f"{r['hit']:<10.4f} "
        f"{r['miss']:<10.4f} "
        f"{r['tmam']:<10.2f} "
        f"{r['rcpi']:<10.2f} "
        f"{r['tcpu']:<10.6f}"
    )