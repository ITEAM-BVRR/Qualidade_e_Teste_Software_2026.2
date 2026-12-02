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
    """
    duplicados = []
    n = len(itens)
    for i in range(n):
        for j in range(i + 1, n):
            if itens[i] == itens[j]:
                if itens[i] not in duplicados:
                    duplicados.append(itens[i])
    return duplicados


def filtrar_clientes_vip(todos_ids: list[int], ids_vip: list[int]) -> list[int]:
    """
    Retorna os IDs presentes tanto em `todos_ids` quanto em `ids_vip`,
    preservando a ordem de `todos_ids`.

    PROBLEMA DE QUALIDADE (Eficiência):
    O operador `in` em uma `list` percorre a lista inteira a cada iteração -> O(N * M).
    """
    resultado = []
    for cid in todos_ids:
        if cid in ids_vip:
            resultado.append(cid)
    return resultado


if __name__ == "__main__":
    print("=== Teste de regressão e benchmark Lab 01 ===")

    # Casos de regressão: sem duplicados, um duplicado e ordem da primeira
    # ocorrência duplicada, sem repetir valores no resultado.
    assert encontrar_duplicados([]) == []
    assert encontrar_duplicados([1, 2, 3]) == []
    assert encontrar_duplicados([1, 2, 1, 2, 1]) == [1, 2]
    print("Testes funcionais de regressão: OK")

    dados = list(range(10_000)) + [42, 999, 5000, 42]

    inicio = time.perf_counter()
    dups = encontrar_duplicados(dados)
    fim = time.perf_counter()

    print(f"Duplicados encontrados: {dups}")
    print(f"Tempo de execução (10.004 itens): {fim - inicio:.4f} segundos")
    print(
        "A lentidão é compatível com a implementação: os laços aninhados "
        "comparam O(N²) pares; a busca linear em `duplicados` pode acrescentar "
        "custo. O tempo medido varia conforme o ambiente."
    )
