
"""
Transformaciones de los datos de ventas.
"""

import pandas as pd


def transform_ventas(records: list[dict]) -> pd.DataFrame:
    """
    Convierte los registros extraídos en un DataFrame
    y realiza conversiones iniciales de tipos de datos.
    """

    df_ventas = pd.DataFrame(records)

    # Conversión de cantidades
    df_ventas["cantidad"] = pd.to_numeric(
        df_ventas["cantidad"],
        errors="coerce"
    )

    # Conversión de precios
    df_ventas["precio_unitario"] = pd.to_numeric(
        df_ventas["precio_unitario"],
        errors="coerce"
    )

    # Conversión de descuentos
    df_ventas["descuento_pct"] = pd.to_numeric(
        df_ventas["descuento_pct"],
        errors="coerce"
    )

    # Conversión de fechas
    df_ventas["fecha"] = pd.to_datetime(
        df_ventas["fecha"],
        format="%Y-%m-%d",
        errors="coerce"
    )

    return df_ventas
