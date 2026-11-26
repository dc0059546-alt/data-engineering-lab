import pandas as pd

datos = {
    "Nombre": ["Ana", "Luis", "Pedro", "Arcadia", "Maximina"],
    "Edad": [22, 35, 28, 19, 40],
    "Ciudad": ["Puebla", "CDMX", "Toluca", "Puebla", "CDMX"],
    "Salario": [12000.0, 18000.0, 15000.0, 22000.0, 30000.0],
}

print(datos)

#diccionario a DataFrame
df = pd.DataFrame(datos)

print("\nDataFrame completo:")
print(df)

# Guardar la máscara booleana de los empleados mayores de 25 años
mascara_edad = df["Edad"] > 25
print(df.loc[mascara_edad])
print(df.loc[df["Edad"]]>25)
print(df.loc[mascara_edad["Nombre","Edad"]])
print(df.loc[df["Edad"]>25,["Nombre", "Salario"]])

print("========================== Query ==============================")

print(df.query("Edad > 25"))

print("========================== where ==============================")

print(df.where(df["Edad"]>25))

print(df.where(df["Edad"]>25, other=0))

# Mostrar todos los registros que cumplen la condición
print("\nEmpleados mayores de 25 años:")
print(mascara_edad)

# Crear las máscaras para las dos condiciones
mascara_edad = df["Edad"] > 25
mascara_salario = df["Salario"] > 16000

# Combinar ambas máscaras y guardar el resultado
resultado = df[mascara_edad & mascara_salario]

# Imprimir el resultado final
print("\nEmpleados mayores de 25 años y con salario superior a 16000:")
print(resultado)

