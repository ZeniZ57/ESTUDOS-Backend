#sistema de ingressos para uma partida de basquete

import sys

class Setor:
    def __init__(self, nome, preco, capacidade):
        self.nome = nome
        self.preco = preco
        self.capacidade = capacidade
        self.ingressos_vendidos = 0

    def vagas_disponiveis(self):
        return self.capacidade - self.ingressos_vendidos

    def vender(self, quantidade):
        if quantidade <= self.vagas_disponiveis():
            self.ingressos_vendidos += quantidade
            return True
        return False

class SistemaBasquete:
    def __init__(self):
        # Definindo os setores do ginásio
        self.setores = {
            "1": Setor("Arquibancada", 50.00, 100),
            "2": Setor("Cadeira VIP", 150.00, 30),
            "3": Setor("Quadra (Courtside)", 500.00, 10)
        }
        self.total_arrecadado = 0.0

    def exibir_menu(self):
        print("\n--- 🏀 SISTEMA DE INGRESSOS: FINAL DA LIGA ---")
        for chave, setor in self.setores.items():
            print(f"{chave}. {setor.nome} | Preço: R${setor.preco:.2f} | Vagas: {setor.vagas_disponiveis()}")
        print("0. Sair e Finalizar")

    def iniciar(self):
        while True:
            self.exibir_menu()
            opcao = input("\nEscolha o setor desejado: ")

            if opcao == "0":
                print(f"\nEncerrando sistema. Total arrecadado: R${self.total_arrecadado:.2f}")
                break

            if opcao in self.setores:
                setor = self.setores[opcao]
                try:
                    qtd = int(input(f"Quantos ingressos para {setor.nome}? "))
                    if qtd <= 0:
                        print("Quantidade inválida.")
                        continue
                    
                    if setor.vender(qtd):
                        valor_compra = qtd * setor.preco
                        self.total_arrecadado += valor_compra
                        print(f"✅ Sucesso! Compra de R${valor_compra:.2f} confirmada.")
                    else:
                        print(f"❌ Erro: Não há vagas suficientes no setor {setor.nome}.")
                except ValueError:
                    print("Por favor, digite um número inteiro.")
            else:
                print("Opção inválida!")

# Execução do programa
if __name__ == "__main__":
    app = SistemaBasquete()
    app.iniciar()