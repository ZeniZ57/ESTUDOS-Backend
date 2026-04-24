import mysql.connector

conexao = mysql.connector.connect(
    host='localhost',
    password='admin1234',
    database='gestao_alimentos',
    user='root'
)

cursor = conexao.cursor()
id_buscar = 1

query = "SELECT nome_alimento, data_validade, quantidade FROM alimentos WHERE id_alimento = %s"
cursor.execute(query, (id_buscar,))
resultado = cursor.fetchone()

if resultado:
    print(f"\n nome do alimento: {resultado[0]} / data de validade: {resultado[1]} / quantidade: {resultado[2]}")

else:
    print("\n ID nao encontrado")

 

while True:
    print("==== SISTEMA DE GESTÃO DE ALIMENTOS ====")
    print("1. Cadastrar Alimento")
    print("2. Visualizar Estoque")
    print("3. Remover Alimento")
    print("4. Atualizar a Quantidade")
    print("5. Sair")

    opcao = input("Escolha uma opção:")

    if opcao == "1":
        nome_alimento = input("Digite o nome do alimento: ")
        data_validade = input("Digite a data de validade (YYYY-MM-DD): ")
        quantidade = int(input("Digite a quantidade: "))
        
        print("Onde vai guardar o alimento? ")
        print("1. Geladeira")
        print("2. Despensa")
        print("3. Freezer")
        print("4. Frutífera")
        
        id_local = int(input("Escolha uma opção: "))
        

        query = "INSERT INTO alimentos (nome_alimento, data_validade, quantidade, id_local) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (nome_alimento, data_validade, quantidade, id_local))
        conexao.commit()
        print("Alimento cadastrado com sucesso!")

    elif opcao == "2":
        query = "SELECT id_alimento, nome_alimento, data_validade, quantidade FROM alimentos"
        cursor.execute(query)
        resultados = cursor.fetchall()
        print("\n=== ESTOQUE DE ALIMENTOS ===")
        for alimentos in resultados:
            print(f"ID: {alimentos[0]} / Nome: {alimentos[1]} / Validade: {alimentos[2]} / Quantidade: {alimentos[3]}")

    elif opcao == "3":
        id_remover = int(input("Digite o ID do alimento a ser removido: "))
        query = "DELETE FROM alimentos WHERE id_alimento = %s"
        cursor.execute(query, (id_remover,))
        conexao.commit()
        print("Alimento removido com sucesso!")   

    elif opcao == "4":
        id_atualizar = int(input("Digite o ID do alimento a ser atualizado: "))
        nova_quantidade = int(input("Digite a nova quantidade: "))
        query = "UPDATE alimentos SET quantidade = quantidade + %s WHERE id_alimento = %s"
        cursor.execute(query, (nova_quantidade, id_atualizar))
        conexao.commit()
        print("quantidade atualizada com sucesso!")

    elif opcao == "5":
        print("Saindo do sistema...")
        break    
cursor.close() 
conexao.close() 
             

   

  

























cursor.close()
conexao.close()    

    
