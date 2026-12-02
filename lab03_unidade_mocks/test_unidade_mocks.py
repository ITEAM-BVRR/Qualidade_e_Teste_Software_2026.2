from unittest.mock import MagicMock
import pytest

from calculadora_desconto import calcular_desconto
from servico_pagamento import ServicoPagamento


# ============================================================
# PARTE 1 — Testes de Unidade com Padrão AAA
# ============================================================

def test_desconto_cupom_iteam10_aaa():
    # Arrange (Preparação)
    valor_original = 200.00
    cupom = " iteam10 "  # Testando com espaços e caixa mista

    # Act (Ação)
    valor_final = calcular_desconto(valor_original, cupom=cupom)

    # Assert (Verificação)
    assert valor_final == 180.00


def test_desconto_cumulativo_vip_e_black20():
    # Arrange
    valor_original = 100.00

    # Act
    valor_final = calcular_desconto(valor_original, cupom="BLACK20", cliente_vip=True)

    # Assert (20% + 5% = 25%)
    assert valor_final == 75.00


def test_valor_negativo_lanca_excecao():
    with pytest.raises(ValueError, match="negativo"):
        calcular_desconto(-50.00)


# ============================================================
# PARTE 2 — Isolamento com Mocks (sem acessar a internet!)
# ============================================================

def test_processar_pedido_aprovado_com_mock():
    # Arrange: criamos um dublê (Mock) do GatewayPagamento
    gateway_mock = MagicMock()
    gateway_mock.cobrar.return_value = {"id": "TX-999", "status": "APROVADO"}
    servico = ServicoPagamento(gateway=gateway_mock)

    # Act
    resultado = servico.processar_pedido(cliente_id="cli-01", valor=150.00)

    # Assert
    assert resultado == {"sucesso": True, "status": "PAGO", "transacao_id": "TX-999"}
    gateway_mock.cobrar.assert_called_once_with(cliente_id="cli-01", valor=150.00)


def test_processar_pedido_recusado_com_mock():
    # Arrange
    gateway_mock = MagicMock()
    gateway_mock.cobrar.return_value = {"id": "TX-402", "status": "RECUSADO"}
    servico = ServicoPagamento(gateway=gateway_mock)

    # Act
    resultado = servico.processar_pedido(cliente_id="cli-02", valor=80.00)

    # Assert
    assert resultado["sucesso"] is False
    assert resultado["status"] == "RECUSADO"


def test_processar_pedido_timeout_do_gateway_com_mock():
    # Arrange: simulando uma falha de rede (side_effect)
    gateway_mock = MagicMock()
    gateway_mock.cobrar.side_effect = TimeoutError("Gateway fora do ar")
    servico = ServicoPagamento(gateway=gateway_mock)

    # Act
    resultado = servico.processar_pedido(cliente_id="cli-03", valor=50.00)

    # Assert
    assert resultado["sucesso"] is False
    assert resultado["status"] == "ERRO_COMUNICACAO"
    assert "fora do ar" in resultado["detalhe"]


# ============================================================
# DESAFIO 1 — Cupom inválido e cupom com espaços/minúsculas
# ============================================================

def test_cupom_invalido_nao_aplica_desconto():
    # Arrange: "DESCONTO99" não existe nas regras (só ITEAM10 e BLACK20)
    valor_original = 100.00
    cupom = "DESCONTO99"

    # Act
    valor_final = calcular_desconto(valor_original, cupom=cupom)

    # Assert: o valor continua o mesmo, nenhum desconto aplicado
    assert valor_final == 100.00


def test_cupom_com_espacos_e_minusculas_funciona():
    # Arrange: o código normaliza com .strip().upper(), então "  iteam10  " vira "ITEAM10"
    valor_original = 200.00
    cupom = "  iteam10  "

    # Act
    valor_final = calcular_desconto(valor_original, cupom=cupom)

    # Assert: 10% de desconto aplicado (200 - 20 = 180)
    assert valor_final == 180.00


# ============================================================
# DESAFIO 2 — Valor zero ou negativo não chama o gateway
# ============================================================

@pytest.mark.parametrize("valor_invalido", [0, 0.0, -10.00])
def test_processar_pedido_valor_invalido_nao_chama_gateway(valor_invalido):
    # Arrange: o mock nem precisa de return_value, pois nunca deve ser chamado
    gateway_mock = MagicMock()
    servico = ServicoPagamento(gateway=gateway_mock)

    # Act & Assert: a validação acontece ANTES da cobrança e lança ValueError
    with pytest.raises(ValueError, match="positivo"):
        servico.processar_pedido(cliente_id="cli-04", valor=valor_invalido)

    # Assert: garante que nenhuma cobrança foi enviada ao gateway externo
    gateway_mock.cobrar.assert_not_called()
