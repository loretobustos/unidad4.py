import sqlite3
from sqlite3 import Error
conexion = sqlite3.connect('empresa.sqlite3')

try:
    cursor=conexion.cursor()   
    query="SELECT * FROM persona"
    cursor.execute(query)
    registros=cursor.fetchall()  # lee toda la tabla
    for item in registros:
        print(item)
except Error as ex:
    print("Ha ocurrido un error:",ex)
finally:
    # cerrando la conexion
    conexion.close()
    print("La conexión ha sido cerrada...")