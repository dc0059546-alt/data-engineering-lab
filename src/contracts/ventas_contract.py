"""
Contrato estructural de la fuente ventas.csv

Politica del contrato:

El contrato sea estricto:

- Falta una columna -> ERROR
- Aparece una columna desconocida ->ERRORR
- Hay un encabezado duplicado -> ERROR 

Los siguientes casos pueden pasar: 

- fecha invalida
- precio -> ABC
- cantidad negativa
- NULL

porque son problemas de contenido, no de estructura
"""

REQUIRED_COLUMNS = [
    "venta_id",
    "linea_id",
    "fecha",
    "cliente_id",
    "producto_id",
    "sucursal_id",
    "cantidad",
    "precio_unitario",
    "descuento_pct"
]