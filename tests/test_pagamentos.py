import pytest
from app.pagamentos import (
    calcular_desconto,
    aplicar_juros_atraso,
    validar_metodo_pagamento,
    processar_reembolso,
)


def test_calcular_desconto():
    # Arrange
    valor = 100
    percentual = 10

    # Act
    resultado = calcular_desconto(valor, percentual)

    # Assert
    assert resultado == 90


def test_aplicar_juros_atraso():
    # Arrange
    valor_pago = 100
    dias_atraso = 5
    dias_ok = 0
    # Juros simples 1% ao dia: valor + valor * 0.01 * dias = 100 + 5 = 105.0

    # Act
    resultado_com_atraso = aplicar_juros_atraso(valor_pago, dias_atraso)
    resultado_sem_atraso = aplicar_juros_atraso(valor_pago, dias_ok)

    # Assert
    assert resultado_com_atraso == 105.0
    assert resultado_sem_atraso == 100.0


def test_validar_metodo_pagamento():
    # Arrange
    metodo_pix = "pix"

    # Act
    aceita_pix = validar_metodo_pagamento(metodo_pix)

    # Assert
    assert aceita_pix is True

    # Arrange
    metodo_cartao_credito = "cartao_credito"

    # Act
    aceita_cartao_credito = validar_metodo_pagamento(metodo_cartao_credito)

    # Assert
    assert aceita_cartao_credito is True

    # Arrange
    metodo_cartao_debito = "cartao_debito"

    # Act
    aceita_cartao_debito = validar_metodo_pagamento(metodo_cartao_debito)

    # Assert
    assert aceita_cartao_debito is True

    # Arrange
    metodo_boleto = "boleto"

    # Act
    aceita_boleto = validar_metodo_pagamento(metodo_boleto)

    # Assert
    assert aceita_boleto is True

    # Arrange
    metodo_pix_maiusculo = "PIX"

    # Act
    aceita_pix_case_insensitive = validar_metodo_pagamento(metodo_pix_maiusculo)

    # Assert
    assert aceita_pix_case_insensitive is True

    # Arrange
    metodo_cheque = "cheque"

    # Act
    rejeita_cheque = validar_metodo_pagamento(metodo_cheque)

    # Assert
    assert rejeita_cheque is False

    # Arrange
    metodo_transferencia = "transferencia_instantanea"

    # Act
    rejeita_formato_indesejado = validar_metodo_pagamento(metodo_transferencia)

    # Assert
    assert rejeita_formato_indesejado is False


def test_processar_reembolso():
    # Arrange
    valor_pago = 638.47
    valor_reembolso = 204.91
    saldo_esperado = valor_pago - valor_reembolso

    # Act
    resultado_valido = processar_reembolso(valor_pago, valor_reembolso)

    # Assert
    assert resultado_valido == pytest.approx(saldo_esperado)

    # Arrange
    valor_pago_superior = 412.33
    valor_reembolso_excessivo = 900.00

    # Act
    resultado_invalido = processar_reembolso(valor_pago_superior, valor_reembolso_excessivo)

    # Assert
    assert resultado_invalido == -1

    # Arrange
    valor_pago_limite = 200.00
    valor_reembolso_limite_exato = 200.00  # Caso de Valor Limite

    # Act
    saldo_apos_reembolso_total = processar_reembolso(valor_pago_limite, valor_reembolso_limite_exato)

    # Assert
    assert saldo_apos_reembolso_total == 0.0

    # Arrange
    valor_pago_fronteira = 200.00
    valor_reembolso_um_real_acima = 201.00  # Caso de Valor Limite

    # Act
    devolucao_irregular = processar_reembolso(valor_pago_fronteira, valor_reembolso_um_real_acima)

    # Assert
    assert devolucao_irregular == -1
