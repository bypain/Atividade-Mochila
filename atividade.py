import time
import random
import os

def ler_arquivo(caminho):
    with open(caminho, 'r') as f:
        linhas = f.readlines()

    primeira_linha = linhas[0].strip().split(',')
    quantidade_itens = int(float(primeira_linha[0]))
    capacidade = float(primeira_linha[1])

    itens = []

    for linha in linhas[1:]:
        if linha.strip() == "":
            continue
        peso, valor = map(float, linha.strip().split(','))
        itens.append((peso, valor))

    return capacidade, itens

def knapsack_exato(itens, capacidade):
    fator = 100
    itens_int = [(int(peso * fator), int(valor)) for peso, valor in itens]
    capacidade = int(capacidade * fator)

    n = len(itens_int)
    dp = [[0] * (capacidade + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        peso, valor = itens_int[i - 1]
        for w in range(capacidade + 1):
            if peso <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - peso] + valor)
            else:
                dp[i][w] = dp[i - 1][w]

    return dp[n][capacidade]

def first_fit(itens, capacidade):
    peso_total = 0
    valor_total = 0

    for peso, valor in itens:
        if peso_total + peso <= capacidade:
            peso_total += peso
            valor_total += valor

    return valor_total

def best_fit(itens, capacidade):
    itens_ordenados = sorted(itens, key=lambda x: x[1] / x[0], reverse=True)

    peso_total = 0
    valor_total = 0

    for peso, valor in itens_ordenados:
        if peso_total + peso <= capacidade:
            peso_total += peso
            valor_total += valor

    return valor_total

def worst_fit(itens, capacidade):
    itens_ordenados = sorted(itens, key=lambda x: x[1] / x[0])

    peso_total = 0
    valor_total = 0

    for peso, valor in itens_ordenados:
        if peso_total + peso <= capacidade:
            peso_total += peso
            valor_total += valor

    return valor_total

def hill_climbing(itens, capacidade, iteracoes=2000):
    n = len(itens)

    def avaliar(solucao):
        peso = sum(itens[i][0] for i in range(n) if solucao[i] == 1)
        valor = sum(itens[i][1] for i in range(n) if solucao[i] == 1)
        return valor if peso <= capacidade else 0

    solucao = [0] * n
    melhor_valor = avaliar(solucao)

    for _ in range(iteracoes):
        nova = solucao[:]
        i = random.randint(0, n - 1)
        nova[i] = 1 - nova[i]

        valor_novo = avaliar(nova)

        if valor_novo > melhor_valor:
            solucao = nova
            melhor_valor = valor_novo

    return melhor_valor

def testar_algoritmos(caminho):
    capacidade, itens = ler_arquivo(caminho)

    algoritmos = [
        ("Exato", knapsack_exato),
        ("First Fit", first_fit),
        ("Best Fit", best_fit),
        ("Worst Fit", worst_fit),
        ("Hill Climbing", hill_climbing)
    ]

    print("\n==============================")
    print(f"Arquivo: {os.path.basename(caminho)}")
    print(f"Capacidade: {capacidade}")
    print(f"Itens: {len(itens)}")
    print("==============================")

    for nome, func in algoritmos:
        inicio = time.time()
        resultado = func(itens, capacidade)
        fim = time.time()

        print(f"\n{nome}")
        print(f"Valor obtido: {resultado}")
        print(f"Tempo: {fim - inicio:.6f} segundos")

if __name__ == "__main__":
    pasta = "./"

    for arquivo in os.listdir(pasta):
        caminho_completo = os.path.join(pasta, arquivo)

        if os.path.isfile(caminho_completo) and arquivo.endswith(".txt"):
            testar_algoritmos(caminho_completo)