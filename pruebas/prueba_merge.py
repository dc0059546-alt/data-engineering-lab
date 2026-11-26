
import pandas as pd

# 1. Tabla original con los datos completos

df_original = pd.DataFrame({
    "source_row_number": [0, 1, 2, 3],
    "producto": ["laptop", "mouse", "teclado", "monitor"],
    "precio": [1200, 25, 45, 300]
})

# 2. Tabla de problemas

diagnostico_problemas = pd.DataFrame({
    "source_row_number": [1, 3],
    "tipo_error": ["Precio_sospechoso", "Sin stock registrado"],
})

# 3. Aplicamos el merge con los parametros de control

df_investigacion = diagnostico_problemas.merge(
    df_original,
    on="source_row_number",
    how="left",
    validate="one_to_one",
    indicator=True
)

print("DataFrame Original")
print(df_original)

print("DataFrame con problemas")
print(diagnostico_problemas)

print("DataFrame resultante despues del merge")
print(df_investigacion)

df_investigacion.drop(columns=["_merge"], inplace=True)

print("DataFrame resultante sin la columna _merge")
print("Datframe resultante sin la columna_merge")
print(df_investigacion)
