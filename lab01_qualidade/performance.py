"""
Lab 01 — Auditoria de Eficiência e Manutenibilidade (ISO/IEC 25010)
Arquivo com implementação propositalmente ineficiente O(N^2) para refatoração em aula.
"""

import time
from collections import Counter


def encontrar_duplicados(itens: list) -> list:
    """
    Retorna uma lista (sem repetição e na ordem da primeira duplicação encontrada)
    com todos os elementos que aparecem mais de uma vez em `itens`.

    PROBLEMA DE QUALIDADE (Eficiência):
    Esta implementação usa laços aninhados e busca linear em lista -> complexidade O(N^2).
    """
    contagem = Counter(itens)
    return [item for item, qtd in contagem.items() if qtd > 1]


def filtrar_clientes_vip(todos_ids: list[int], ids_vip: list[int]) -> list[int]:
    """
    Retorna os IDs presentes tanto em `todos_ids` quanto em `ids_vip`,
    preservando a ordem de `todos_ids`.

    PROBLEMA DE QUALIDADE (Eficiência):
    O operador `in` em uma `list` percorre a lista inteira a cada iteração -> O(N * M).
    """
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
