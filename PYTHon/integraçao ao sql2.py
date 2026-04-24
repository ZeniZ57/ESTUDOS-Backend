import mysql.connector

conexao = mysql.connector.connect(
    host='localhost',
    password='admin1234',
    database='cadastro',
    user='root'
    )
cursor = conexao.cursor()

id_buscar = 10


query = "SELECT nome, nascimento, nacionalidade FROM pessoas WHERE id = %s"


cursor.execute(query, (id_buscar,))

resultado = cursor.fetchone()

if resultado:
    print(f"\n nome: {resultado[0]} / nascimento: {resultado[1]} / nacionalidade: {resultado[2]}")


else:
    print("\n ID nao encontrado")

cursor.close()
conexao.close()