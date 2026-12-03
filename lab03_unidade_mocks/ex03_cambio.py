"""
Exercício 3 — Simulando falhas de rede com side_effect: Conversor de Moeda
"""


class ConversorMoeda:
    def __init__(self, api_cambio):
        # Dependência externa injetada: no teste, recebe um MagicMock
        self.api_cambio = api_cambio

    def converter_para_dolar(self, valor_brl: float) -> float | None:
        # Validação ANTES de consultar a API
        if valor_brl <= 0:
            raise ValueError("Valor deve ser positivo.")

        # Qualquer falha da API (rede, timeout...) vira None, sem quebrar o programa
        try:
            cotacao = self.api_cambio.obter_cotacao("USD")
        except Exception:
            return None

        return round(valor_brl / cotacao, 2)
