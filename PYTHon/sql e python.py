cursor = conexao.cursor()

        # 1. Definindo o que você quer buscar (Pode ser por ID ou Nome)
        id_alien = 6
        
        # 2. Preparando a Query SQL
        query = "SELECT nome, poder FROM aliens WHERE id = %s"
        
        # 3. Executando a busca com segurança (usando tupla para evitar SQL Injection)
        cursor.execute(query, (id_alien,))
        
        # 4. Pegando o resultado
        resultado = cursor.fetchone()

        if resultado:
            nome_alien, poder_alien = resultado
            print(f"\n👽 Alien Encontrado!")
            print(f"Nome: {nome_alien}")
            print(f"Poder: {poder_alien}")
        else:
            print("\n⚠️ Nenhum alien encontrado com esse ID.")