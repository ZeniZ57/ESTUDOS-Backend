import mysql.connector
import random

conexao = mysql.connector.connect(
    host='localhost',
    password='admin1234',
    database='biblioteca_biblica',
    user='root'
)

cursor = conexao.cursor()
query = "SELECT texto, referencia FROM frases"
cursor.execute(query)
frases = cursor.fetchall()
frase_aleatoria = random.choice(frases)[0]
referencia = random.choice(frases)[1]
print(f"\n Frase da Biblia: {frase_aleatoria} | {referencia}")

cursor.close()
conexao.close()



