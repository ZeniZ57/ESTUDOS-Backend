import mysql.connector

try:
    conexao = mysql.connector.connect(
        host='localhost',
        user='root',
        password='admin1234', # Use a senha que funcionou no Workbench!
        database='omnitrix'
    )

    if conexao.is_connected():
        # O CURSOR TEM QUE ESTAR AQUI DENTRO!
        cursor = conexao.cursor()
        
        id_buscar = 8
        query = "SELECT nome, poder FROM aliens WHERE id = %s"
        
        cursor.execute(query, (id_buscar,))
        resultado = cursor.fetchone()

        if resultado:
            print(f"\n✅ Alien: {resultado[0]} | Poder: {resultado[1]}")
        else:
            print("\n⚠️ ID não encontrado.")

except mysql.connector.Error as erro:
    print(f"❌ Erro: {erro}")

finally:
    # A CONEXÃO SÓ FECHA AQUI, NO FINAL DE TUDO!
    if 'conexao' in locals() and conexao.is_connected():
        cursor.close()
        conexao.close()
        print("\n🔌 Conexão encerrada com segurança.")

         