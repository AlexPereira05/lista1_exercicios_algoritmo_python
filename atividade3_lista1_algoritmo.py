import time
import random

comparacoes_sequencial = 0
comparacoes_binaria = 0


# ---------- PESQUISA SEQUENCIAL ----------
def pesquisa_sequencial(lista, valor):
    """Percorre a lista elemento por elemento até encontrar o valor desejado."""
    global comparacoes_sequencial
    for i, j in enumerate(lista):
        comparacoes_sequencial += 1
        if j == valor:
            return i
    return -1


# ---------- PESQUISA BINÁRIA ----------
def pesquisa_binaria(lista, valor):
    """Busca o valor pela técnica de divisão da lista ao meio."""
    baixo = 0
    alto = len(lista) - 1
    global comparacoes_binaria

    while baixo <= alto:
        meio = (baixo + alto) // 2
        comparacoes_binaria += 1
        chute = lista[meio]

        if chute == valor:
            return meio
        elif chute > valor:
            alto = meio - 1
        else:
            baixo = meio + 1
    return -1


# ============================= EXERCÍCIO 1 =============================
print("\n------------------------------------------ EXERCÍCIO 1 ------------------------------------------")

lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(f"A pesquisa identificou que o número está presente no índice de posição: {pesquisa_sequencial(lista, 9)}")
print(f"A pesquisa identificou que o número de comparações feitas foi de: {comparacoes_sequencial}\n")


# ============================= EXERCÍCIO 2 =============================
print("\n------------------------------------------ EXERCÍCIO 2 ------------------------------------------")

lista_ordenada = list(range(1, 101))

inicio_sequencial = time.perf_counter()
print(f"A pesquisa Sequencial identificou que o número está presente no índice de posição: {pesquisa_sequencial(lista_ordenada, 99)}")
final_sequencial = time.perf_counter()

inicio_binaria = time.perf_counter()
print(f"A pesquisa Binária identificou que o número está presente no índice de posição: {pesquisa_binaria(lista_ordenada, 99)}\n")
final_binaria = time.perf_counter()

print(f"Foram feitas {comparacoes_sequencial} comparações na lista ordenada, via Pesquisa Sequencial.")
print(f"Foram feitas {comparacoes_binaria} comparações na lista ordenada, via Pesquisa Binária.\n")

print(f"Tempo de execução (Pesquisa Sequencial): {final_sequencial - inicio_sequencial:.10f} segundos")
print(f"Tempo de execução (Pesquisa Binária):   {final_binaria - inicio_binaria:.10f} segundos\n")


# ============================= EXERCÍCIO 3 =============================
print("\n------------------------------------------ EXERCÍCIO 3 ------------------------------------------")

def medir_tempo(tamanho):
    """Compara o tempo de execução da pesquisa sequencial e binária."""
    global comparacoes_sequencial, comparacoes_binaria
    lista = list(range(tamanho))
    valor = tamanho

    comparacoes_sequencial = 0
    comparacoes_binaria = 0

    inicio = time.perf_counter()
    pesquisa_sequencial(lista, valor)
    tempo_seq = time.perf_counter() - inicio

    inicio = time.perf_counter()
    pesquisa_binaria(lista, valor)
    tempo_bin = time.perf_counter() - inicio

    print(f"\nLista com {tamanho:,} elementos:")
    print(f"Pesquisa Sequencial: {tempo_seq:.10f} segundos ({comparacoes_sequencial} comparações)")
    print(f"Pesquisa Binária:    {tempo_bin:.10f} segundos ({comparacoes_binaria} comparações)")


for tamanho in [10_000, 100_000, 1_000_000]:
    medir_tempo(tamanho)


# ============================= EXERCÍCIO 4 =============================
print("\n------------------------------------------ EXERCÍCIO 4 ------------------------------------------")

def ordenacao_selecao(lista, mostrar_passos=False):
    """Ordena uma lista pelo método da seleção (Selection Sort)."""
    n = len(lista)
    for i in range(n - 1):
        indice_min = i
        for j in range(i + 1, n):
            if lista[j] < lista[indice_min]:
                indice_min = j

        if indice_min != i:
            lista[i], lista[indice_min] = lista[indice_min], lista[i]
            if mostrar_passos:
                print(f"Passo {i + 1}: trocou {lista[indice_min]} ↔ {lista[i]}")
                print("Lista atual:", lista)
                print("-" * 40)
    return lista


# Demonstração passo a passo
print(" Demonstração passo a passo da Ordenação por Seleção:\n")
lista_demo = [64, 25, 12, 22, 11]
print("Lista original:", lista_demo, "\n")
ordenacao_selecao(lista_demo, mostrar_passos=True)
print(" Lista ordenada:", lista_demo)
print("\n" + "=" * 60 + "\n")

# Comparação de desempenho
print(" Comparando tempos de execução com 1.000 elementos...\n")

lista = random.sample(range(1, 5000), 1000)
lista1 = lista.copy()
lista2 = lista.copy()

inicio_sel = time.perf_counter()
ordenacao_selecao(lista1)
fim_sel = time.perf_counter()

inicio_sorted = time.perf_counter()
sorted(lista2)
fim_sorted = time.perf_counter()

print(f"Tempo (Selection Sort): {fim_sel - inicio_sel:.6f} segundos")
print(f"Tempo (sorted()):        {fim_sorted - inicio_sorted:.6f} segundos")
print(f"\n sorted() foi aproximadamente {(fim_sel - inicio_sel)/(fim_sorted - inicio_sorted):.1f}x mais rápido.\n")


# ============================= EXERCÍCIO 5 =============================
print("\n------------------------------------------ EXERCÍCIO 5 ------------------------------------------")

def fatorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fatorial(n - 1)

def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

def soma_acumulada(n):
    if n == 0:
        return 0
    else:
        return n + soma_acumulada(n - 1)

print("=== Testes da função fatorial(n) ===")
for i in range(0, 7):
    print(f"fatorial({i}) = {fatorial(i)}")

print("\n=== Testes da função fibonacci(n) ===")
for n in [0, 1, 5, 10]:
    print(f"fibonacci({n}) = {fibonacci(n)}")

print("\n=== Teste da função soma_acumulada(n) ===")
n = 10
print(f"soma_acumulada({n}) = {soma_acumulada(n)}")


# ============================= EXERCÍCIO 6 =============================
print("\n------------------------------------------ EXERCÍCIO 6 ------------------------------------------")

def quicksort(lista):
    if len(lista) <= 1:
        return lista
    else:
        pivo = lista[len(lista) // 2]
        menores = [x for x in lista if x < pivo]
        iguais = [x for x in lista if x == pivo]
        maiores = [x for x in lista if x > pivo]
        return quicksort(menores) + iguais + quicksort(maiores)

# Reuso da ordenacao_selecao
def ordenacao_selecao(lista):
    n = len(lista)
    for i in range(n - 1):
        indice_min = i
        for j in range(i + 1, n):
            if lista[j] < lista[indice_min]:
                indice_min = j
        lista[i], lista[indice_min] = lista[indice_min], lista[i]
    return lista

lista = random.sample(range(1, 100_001), 10_000)
lista_quick = lista.copy()
lista_sel = lista.copy()

inicio_quick = time.perf_counter()
lista_quick_ordenada = quicksort(lista_quick)
fim_quick = time.perf_counter()

inicio_sel = time.perf_counter()
ordenacao_selecao(lista_sel)
fim_sel = time.perf_counter()

print(f"Tempo (Quicksort):       {fim_quick - inicio_quick:.10f} segundos")
print(f"Tempo (Selection Sort):  {fim_sel - inicio_sel:.10f} segundos")
print(f"\n O Quicksort foi aproximadamente {(fim_sel - inicio_sel)/(fim_quick - inicio_quick):.1f}x mais rápido.")


# ============================= EXERCÍCIO 7 =============================
print("\n------------------------------------------ EXERCÍCIO 7 ------------------------------------------")

lista = random.sample(range(1, 10_001), 1000)
print("Lista com 1000 números inteiros aleatórios gerada!\n")

# 2. Medir tempo de execução das ordenações
metodos = {
    "Selection Sort": ordenacao_selecao,
    "Quicksort": quicksort,
    "sorted() (Python)": sorted
}

resultados = {}

for nome, funcao in metodos.items():
    lista_copia = lista.copy()
    inicio = time.perf_counter()
    lista_ordenada = funcao(lista_copia)
    fim = time.perf_counter()
    resultados[nome] = fim - inicio

# 3. Mostrar resultados
print("⏱️  TEMPO DE EXECUÇÃO (ORDENAÇÃO)")
print("=" * 45)
print(f"{'Método':<20} | {'Tempo (s)':>10}")
print("-" * 45)
for metodo, tempo in resultados.items():
    print(f"{metodo:<20} | {tempo:>10.6f}")
print("=" * 45, "\n")

# 4. Escolher valor a ser buscado
valor = int(input("Digite um número para buscar na lista ordenada: "))

# 5. Fazer buscas
lista_ordenada = sorted(lista)
comparacoes_sequencial = 0
comparacoes_binaria = 0

indice_seq = pesquisa_sequencial(lista_ordenada, valor)
comps_seq = comparacoes_sequencial

indice_bin = pesquisa_binaria(lista_ordenada, valor)
comps_bin = comparacoes_binaria

# 6. Exibir resultados
print("\n🔍 RESULTADOS DAS BUSCAS")
print("=" * 45)
if indice_seq != -1:
    print(f"Pesquisa Sequencial: Valor encontrado no índice {indice_seq}")
else:
    print("Pesquisa Sequencial: Valor não encontrado.")
print(f"Comparações: {comps_seq}")

if indice_bin != -1:
    print(f"\nPesquisa Binária: Valor encontrado no índice {indice_bin}")
else:
    print("\nPesquisa Binária: Valor não encontrado.")
print(f"Comparações: {comps_bin}")
print("=" * 45)

# 7. Comparação final
if comps_bin > 0:
    print(f"\n A pesquisa binária fez aproximadamente {comps_seq/comps_bin:.1f}x menos comparações.\n")

print("\n------------------------------------------ EXERCÍCIO 8 ------------------------------------------")

def soma_lista_recursiva(lista):
    if not lista:
        return 0
    else:
        return lista[0] + soma_lista_recursiva(lista[1:])

def pesquisa_binaria_recursiva(lista, valor, inicio=0, fim=None):
    if fim is None:
        fim = len(lista) - 1
    if inicio > fim:
        return -1
    meio = (inicio + fim) // 2
    if lista[meio] == valor:
        return meio
    elif lista[meio] > valor:
        return pesquisa_binaria_recursiva(lista, valor, inicio, meio - 1)
    else:
        return pesquisa_binaria_recursiva(lista, valor, meio + 1, fim)

lista = [random.randint(1, 150) for _ in range(20)]

print(f"Lista original:\n{lista}\n")

# Soma acumulada (recursiva)
soma_total = soma_lista_recursiva(lista)
print(f"Soma acumulada dos elementos: {soma_total}\n")

# Ordena com quicksort
inicio_ordenacao = time.perf_counter()
lista_ordenada = quicksort(lista)
fim_ordenacao = time.perf_counter()

print(f"Lista ordenada (quicksort):\n{lista_ordenada}\n")
print(f"Tempo de ordenação: {fim_ordenacao - inicio_ordenacao:.8f} segundos\n")

# Pesquisa binária para o número 100
indice = pesquisa_binaria_recursiva(lista_ordenada, 100)
if indice != -1:
    print(f"O número 100 está presente na posição {indice} da lista ordenada.\n")
else:
    print("O número 100 não está presente na lista.\n")

# Fatorial do maior número
maior = max(lista_ordenada)
fat_maior = fatorial(maior)
print(f"Maior número da lista: {maior}")
print(f"Fatorial de {maior}: {fat_maior}\n")

# Fibonacci do tamanho da lista
n = len(lista)
fib_n = fibonacci(n)
print(f"O {n}º número de Fibonacci é: {fib_n}\n")


