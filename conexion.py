import sqlite3

conn = sqlite3.connect('empresa.sqlite3')

# cursor es un objeto de Python que hace las veces
# de puente entre Python y la BD

c=conn.cursor()

c.execute("""
    CREATE TABLE persona (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        apellidos TEXT NOT NULL,
        nombres TEXT NOT NULL,
        edad INTEGER          
    )
""")
conn.commit()
conn.close()
