import mysql.connector
from mysql.connector import Error

def conectar():
    """ Estabelece a conexão com o banco de dados """
    try:
        conexao = mysql.connector.connect(
            host='localhost',
            user='root',
            password='senha SQL', # <--- COLOQUE SUA SENHA AQUI
            database='valimarket'
        )
        return conexao
    except Error as e:
        print(f"\n[ERRO DE CONEXÃO]: {e}")
        return None

def listar_ofertas():
    """ Exibe as ofertas atuais unindo dados de produtos e empresas """
    conn = conectar()
    if conn:
        cursor = conn.cursor()
        print("\n" + "="*50)
        print("         OFERTAS ATUAIS - VALIMARKET")
        print("="*50)
        
        # SQL com JOIN para mostrar o nome da loja, não só o ID
        sql = """SELECT p.id_produto, p.nome_produto, p.preco_promocional, 
                        p.quantidade, p.data_validade, e.nome_fantasia 
                 FROM produtos p
                 JOIN empresas e ON p.id_empresa = e.id_empresa"""
        
        cursor.execute(sql)
        ofertas = cursor.fetchall()
        
        if not ofertas:
            print("Nenhum produto cadastrado no sistema.")
        else:
            for f in ofertas:
                print(f"ID: {f[0]} | Item: {f[1]} | Estoque: {f[3]}")
                print(f"   Preço: R$ {f[2]:.2f} | Vencimento: {f[4]} | Loja: {f[5]}")
                print("-" * 50)
        
        cursor.close()
        conn.close()

def cadastrar_produto():
    """ Insere um novo item vinculando a uma empresa existente """
    conn = conectar()
    if conn:
        cursor = conn.cursor()
        print("\n--- CADASTRO DE ITEM ---")
        try:
            id_emp = int(input("ID da Empresa: "))
            nome = input("Nome do Produto: ")
            p_orig = float(input("Preço Original (ponto para decimais): "))
            p_promo = float(input("Preço Promocional: "))
            validade = input("Validade (AAAA-MM-DD): ")
            qtd = int(input("Quantidade Inicial: "))

            sql = """INSERT INTO produtos (id_empresa, nome_produto, preco_original, 
                     preco_promocional, data_validade, quantidade) 
                     VALUES (%s, %s, %s, %s, %s, %s)"""
            
            cursor.execute(sql, (id_emp, nome, p_orig, p_promo, validade, qtd))
            conn.commit()
            print(f"\n[OK] {nome} registrado com sucesso!")
        except Error as e:
            print(f"[ERRO MYSQL]: {e}")
        finally:
            cursor.close()
            conn.close()

def atualizar_quantidade():
    """ SOMA a nova quantidade ao estoque que já existe no banco """
    listar_ofertas() # Mostra o que tem pra você saber o ID
    conn = conectar()
    if conn:
        cursor = conn.cursor()
        print("\n--- INCREMENTAR ESTOQUE ---")
        try:
            id_p = int(input("Digite o ID do produto que deseja atualizar: "))
            adicional = int(input("Quanto deseja ADICIONAR ao estoque atual? "))

            # Lógica de SOMA (quantidade = quantidade + novo valor)
            sql = "UPDATE produtos SET quantidade = quantidade + %s WHERE id_produto = %s"
            cursor.execute(sql, (adicional, id_p))
            conn.commit()

            if cursor.rowcount > 0:
                print(f"\n[SUCESSO] Foram adicionadas {adicional} unidades ao estoque!")
            else:
                print("\n[!] ID não encontrado. Nada foi alterado.")
        except Error as e:
            print(f"[ERRO MYSQL]: {e}")
        finally:
            cursor.close()
            conn.close()

# --- MENU PRINCIPAL ---
if __name__ == "__main__":
    while True:
        print("\n==========================")
        print("    VALIMARKET TERMINAL   ")
        print("==========================")
        print("1. Consultar Ofertas")
        print("2. Cadastrar Produto")
        print("3. Adicionar Estoque (+)")
        print("4. Sair")
        
        escolha = input("\nSelecione uma opção: ")

        if escolha == '1':
            listar_ofertas()
        elif escolha == '2':
            cadastrar_produto()
        elif escolha == '3':
            atualizar_quantidade()
        elif escolha == '4':
            print("Desconectando do sistema...")
            break
        else:
            print("Opção inválida, tente novamente.")