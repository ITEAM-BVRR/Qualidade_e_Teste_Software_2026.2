"""
Lab 01 — Auditoria de Eficiência e Manutenibilidade (ISO/IEC 25010)
Arquivo com implementação propositalmente ineficiente O(N^2) para refatoração em aula.
"""

import time


def encontrar_duplicados(itens: list) -> list:
    """
    Retorna uma lista (sem repetição e na ordem da primeira duplicação encontrada)
    com todos os elementos que aparecem mais de uma vez em `itens`.

    PROBLEMA DE QUALIDADE (Eficiência):
    Esta implementação usa laços aninhados e busca linear em lista -> complexidade O(N^2).

    REFATORAÇÃO: duas passadas lineares usando `set` (busca O(1)) -> complexidade O(N).
    """
    # DEFEITO DE EFICIÊNCIA (original): laços aninhados + `in` em lista -> O(N^2)
    # duplicados = []
    # n = len(itens)
    # for i in range(n):
    #     for j in range(i + 1, n):
    #         if itens[i] == itens[j]:
    #             if itens[i] not in duplicados:
    #                 duplicados.append(itens[i])
    # return duplicados

    # CORREÇÃO: duas passadas lineares (O(N) + O(N) = O(N)).
    # 1ª passada: `vistos` (set) detecta quem se repete, com busca O(1).
    vistos = set()
    repetidos = set()
    for item in itens:
        if item in vistos:
            repetidos.add(item)
        else:
            vistos.add(item)

    # 2ª passada: monta o resultado na ordem da PRIMEIRA aparição de cada item,
    # igual ao comportamento original (ex: [1, 2, 3, 2, 4, 1] -> [1, 2]).
    duplicados = []
    ja_adicionados = set()
    for item in itens:
        if item in repetidos and item not in ja_adicionados:
            ja_adicionados.add(item)
            duplicados.append(item)
    return duplicados


def filtrar_clientes_vip(todos_ids: list[int], ids_vip: list[int]) -> list[int]:
    """
    Retorna os IDs presentes tanto em `todos_ids` quanto em `ids_vip`,
    preservando a ordem de `todos_ids`.

    PROBLEMA DE QUALIDADE (Eficiência):
    O operador `in` em uma `list` percorre a lista inteira a cada iteração -> O(N * M).

    REFATORAÇÃO: converter `ids_vip` para `set` antes do laço -> O(N + M).
    """
    # DEFEITO DE EFICIÊNCIA (original): `in` em lista dentro do laço -> O(N * M)
    # resultado = []
    # for cid in todos_ids:
    #     if cid in ids_vip:
    #         resultado.append(cid)
    # return resultado

    # CORREÇÃO: set criado uma vez só; cada busca passa a ser O(1)
    vips = set(ids_vip)
    return [cid for cid in todos_ids if cid in vips]


if __name__ == "__main__":
    print("=== Benchmark Lab 01 (Versão Atual) ===")
    dados = list(range(10_000)) + [42, 999, 5000, 42]

    inicio = time.perf_counter()
    dups = encontrar_duplicados(dados)
    fim = time.perf_counter()

    print(f"Duplicados encontrados: {dups}")
    print(f"Tempo de execução (10.004 itens): {fim - inicio:.4f} segundos")
