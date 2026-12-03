# ✅ Respostas — Lab 02

## Missão principal: `validador_pix.py`

| # | Erro (humano) | Defeito (linha no código) | Falha (observada no teste) | Correção |
|---|---------------|---------------------------|----------------------------|----------|
| 1 | Programador entendeu "valor positivo" como "não negativo", esquecendo que zero é inválido | `if valor < 0:` | `test_limites_periodo_diurno[0.0-False]` → `assert True is False` (PIX de R$ 0,00 aprovado) | `if valor <= 0:` |
| 2 | Programador tratou o limite noturno como exclusivo, sendo que a regra diz "inclusive" | `if valor >= LIMITE_NOTURNO:` | `test_limites_periodo_noturno[1000.0-True]` → `assert False is True` (R$ 1.000,00 à noite bloqueado) | `if valor > LIMITE_NOTURNO:` |
| 3 | Mesmo equívoco de fronteira no limite diurno | `if valor >= LIMITE_DIURNO:` | `test_limites_periodo_diurno[5000.0-True]` → `assert False is True` (R$ 5.000,00 de dia bloqueado) | `if valor > LIMITE_DIURNO:` |

**Código morto:** o bloco `if valor > 10000: return False, "Alerta de fraude legado."` ficava depois do `return True, "PIX aprovado."`, então nunca era executado. Foi removido.

> ⚠️ **Observação sobre a cobertura:** no Python 3.12+, o compilador descarta o código que fica depois de um `return`. Por isso o `pytest --cov` mostrou **100% sem nenhuma linha em `Missing`**, mesmo com o código morto presente. Ele só foi identificado pela leitura do código (inspeção estática). Em versões mais antigas do Python, essas linhas apareceriam na coluna `Missing`.

## Exercício 3: `ex03_frete.py`

- **Falha:** `test_limites_frete[200.0-0.0]` falhou porque a compra de R$ 200,00 retornou `25.0` em vez de `0.0`.
- **Defeito:** `if valor_compra > 200.0:`, que deveria ser `>=`.
- **Erro humano:** o programador ignorou o "inclusive" da regra "a partir de R$ 200,00".
- **Código morto:** `if valor_compra > 1000.0: return 0.0`, que vinha depois do `return 25.0`. Foi removido (mesma observação sobre a cobertura no Python 3.12).

## Resultado final

```
pytest lab02_fundamentos/ --cov=lab02_fundamentos --cov-report=term-missing
29 passed — TOTAL 100% de cobertura
```
