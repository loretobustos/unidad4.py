import sqlite3
from sqlite3 import Error
conexion = sqlite3.connect('empresa.sqlite3')

try:
    # Creando un "cursor": puente entre Python y la BD
    cursor=conexion.cursor()    # se ha creado un cursor (llamador cursor)
    query="SELECT * FROM persona WHERE id=3"
    cursor.execute(query)
    registro=cursor.fetchone()  # lee el registro indicado
    print("Registro encontrado:")
    print(registro)
except Error as ex:
    print("Ha ocurrido un error:",ex)
finally:
    # cerrando la conexion
    conexion.close()
    print("La conexión ha sido cerrada...")

# TAREA: ¿Qué pasa si el "id" no existe?

