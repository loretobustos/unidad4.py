import sqlite3
conn = sqlite3.connect('empresa.sqlite3')
c=conn.cursor()

# INSERTANDO UN REGISTRO EN LA TABLA: FORMA 1
# query="INSERT INTO persona (apellidos,nombres,edad) VALUES ('Gutierrez','Javiera',23)"
# c.execute(query)

# INSERTANDO VARIAS PERSONAS A LA TABLA persona: FORMA 2 (USANDO LISTA - TUPLAS)

datos=[
    ('Gutierrez','Luis',30),
    ('Abarca','Jimena',60),
    ('Olivos','Teresa',84)    
]
c.executemany("INSERT INTO persona (apellidos,nombres,edad) VALUES (?,?,?)",datos)


conn.commit()
conn.close()
