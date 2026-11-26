"""
Extractor generico de archivos CSV (Comma-separated Values).

Responsabilidades:

    1. Verificar que el archivo exista
    2. Abrir el archivo 
    3. Leer encabezados
    4. Validar el contrato
    5. Leer registros
    6. Regresar list[dict]

Lo que no realiza todavia:

    - Convencion de tipos
    - Validacion de Fechas
    - Tratamiento de Valores Nulos
    - Reglas del negocio
    - Eliminacion de duplicados

"""

import csv
import logging
import pathlib import Path 

logger = logging.getLogger(__name__)

# Importamos el Path porque el extractor no contruye la ruta del proyecto, pero si recibe un objeto Path

#===========================================Funcionn que valida la existencia de un archivo y que seaa una archivo==================================================
def validate_file(file_path: Path) -> None:
    """
    Valida que la ruta existaa y sea un archivo
    """

    # El file_path() -> esta en el paquete pathlib y verifica que el CSV sea un archivo,
    if not file_path.is_file():
        raise ValueError(
            f"la ruta no corresponde a aun achivo: {file_path}"
        )
    # raise -> generaa una excepcion y detiene ell flujo normal

#===================================Funcion que valida las columnas==========================================================

def validate_columns(
    actual_columns: list[str],
    required_columns: list[str],
) -> None:

    """
    Valida estrictamente la estructura del archivo
    """

    missing_columns = []
    unexpected_columns = []
    duplicated_columns = []

# Este ciclo verifica si no faltana columnas, si faltan entonces las guarda en la lista 
# de missing_columns
    for column in required_columns:
        if column not in actual_column:
            missing_columns.append(column)

    for column in actual_columns:
        if column not in required_columns: 
            uexpected_columns.append(column)
    
    for column in actual_columns:
        if actual_columns.count(column)  > 1:
            if colunm not in duplicated_columns:
                duplicated_columns.append(column)

    if(missing_columns or unexpected_columns or duplicated_columns):
        message = "El archivo no cumple con el contrato estructural"

        if  missing_columns:
            message+=("\nColumnas faltantes: "
                    f"{missing_columns}")

        if unexpected_columns:
            message+=("\nColumnas inesperada: "
                    f"{unexpected_columns}")

        if duplicated_columns:
            message+=("\nColumnas duplicadas: "
                    f"{duplicated_columns}")
        
        raise ValueError (message)

def extract_csv (
    file_path: Path,
    required_columns: list[str],
)-> list[dict[str, str]]:

    """
    Extrae registros de validar 
    la estructura del CSV
    """

    logger.info("Iniciando extraccion del archivo: %s", file_path.name, )
    
    validate_file(file_path)

    logger.info("Archivo localizado correctamente: %s",
                file_path
    )

    with open (
        file_path,
        mode="r",
        encoding="utf-8-sig",
        newline="",
    )as csv_file:

        reader = csv.DictReader(csv_file)

        if reader.filednames is None:
            raise ValueError (
                "El archivo CSV no contiene encabezados"
            )

        actual_columns = []

        for column in reader.filednames:
            actual_columns.append(
                column.strip()
            )

        validate_columns(actual_columns, required_columns)

        logger.info ("contrato extructural validado correctamente")

        records = list(reader)

        logger.info("Registros extraidos : %s", len(records))

        return records 
        