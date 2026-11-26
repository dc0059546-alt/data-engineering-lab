# Comandos importantes

1. Hacer un .tar de una imagen que ya esta en la computadora 

```bash
    docker save -o <nombre_del_archivo>.tar <nombre_de_la_imagen>
```

2.  Cargar la imagen desde un archivo .tar:

```bash
    docker load -i <nombre_del_archivo>.tar
```

# Tipos de 
 Listas -> []
 tupla -> ()
 Diccionario: {clave: valor}

 Tomar dos listas de columnas -> Convertir a un set
                              -> Comprobar A - B,  B - A

Un set es coleccion donde:
    1. No importa el orden
    2. No se permiten los duplicados 
    3. Son utiles para responder preguntas de pertenencia:
            ¿Esta esto?, ¿Que falta?, ¿Que sabe?