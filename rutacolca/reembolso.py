"""Cálculo de reembolsos de la historia HU-RC-21."""

from decimal import ROUND_HALF_UP, Context, Decimal, InvalidOperation, localcontext

from rutacolca import politica

_CENTAVO = Decimal("0.01")
_FACTORES = {0: Decimal("0"), 50: Decimal("0.5"), 100: Decimal("1")}


def _decimal_finito(valor, campo):
    try:
        numero = Decimal(str(valor))
    except InvalidOperation as error:
        raise ValueError(f"{campo} debe ser un número finito.") from error
    if not numero.is_finite():
        raise ValueError(f"{campo} debe ser un número finito.")
    return numero


def _porcentaje(horas_antes, motivo):
    if motivo in ("clima", "operador") or horas_antes >= 72:
        return 100
    if horas_antes >= 24:
        return 50
    return 0


def calcular_reembolso(monto_pagado, horas_antes, motivo):
    """Devuelve el monto en soles, el porcentaje y si se deriva a supervisión."""
    pago = _decimal_finito(monto_pagado, "El monto pagado")
    horas = _decimal_finito(horas_antes, "La anticipación")
    if not 0 < pago <= 10_000:
        raise ValueError("El monto pagado debe ser mayor a cero y hasta S/ 10 000.")
    if horas < 0:
        raise ValueError("La anticipación no puede ser negativa.")
    if motivo not in politica.MOTIVOS:
        raise ValueError("Motivo de cancelación desconocido.")

    porcentaje = _porcentaje(horas, motivo)
    # Conserva los dígitos del pago al aplicar el porcentaje antes de redondear.
    precision = max(28, len(pago.as_tuple().digits) + 1)
    with localcontext(Context(prec=precision)):
        monto = (pago * _FACTORES[porcentaje]).quantize(_CENTAVO, rounding=ROUND_HALF_UP)
    return {
        "monto": monto,
        "porcentaje": porcentaje,
        "requiere_supervisor": monto > politica.LIMITE_AGENTE,
    }
