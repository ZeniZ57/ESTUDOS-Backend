import random
#aqui é a biblioteca que pode gerar numeros aleatorios

print("bem vindo ao jogo de adivinhaçao!")

numero_aleatorio = random.randint(1, 5) #nessa parte ele vai gerar um numero aleatorio entre 1 e 5
tentativas = 3 #quantidade de tentativas que o jogador tem pra acertar o numero
while tentativas > 0: #já aqui eu coloquei while para criar um loop
    chute = int(input("digite um numero entre 1 e 5:"))
    if chute == numero_aleatorio:
        print("parabens, voce acertou!")
        break #aqui se acertar o numero ele para o jogo dando a vitória
    else:
        print("voce errou, tente novamente!")
        tentativas -= 1 #aqui se errar o numero ele tira 1 tentativa
        print(f"voce tem {tentativas} tentativas restantes")
        
        if tentativas == 0: #se as tentativas zerarem, fim de jogo
            print(f"suas tentativas acabaram, o numero era {numero_aleatorio}")