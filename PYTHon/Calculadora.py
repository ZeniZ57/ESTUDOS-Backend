# vamos fazer uma calculadora
continuar = "s"

while continuar == "s": #nessa parte eu coloquei um while pra fazer um looping, se o usuario quiser continuar fazendo operaçoes, ele continua, ou se nao quiser ele para o programa 

             
 num1 = float(input("digite o primeiro numero:"))
 num2 = float(input("digite o segundo numero:"))
 operaçao = input("digite a operaçao que deseja realizar (+, -, *, /):") #aqui eu coloquei as quatro operaçoes matematicas basicas, e o usuario tem q escolher uma delas para fazer o calculo

 if operaçao == "+":
    resultado = num1 + num2
    print(f"o resultado de {num1} + {num2} é {resultado}") #aqui ele mostra o resultado da operaçao, assim como as demais logo abaixo

 elif operaçao == "-":
    resultado = num1 - num2
    print(f"o resultado de {num1} - {num2} é {resultado} ") 


 elif operaçao == "*":
    resultado = num1 * num2
    print(f"o resultado de {num1} * {num2} é {resultado}")

 elif operaçao == "/":
    resultado = num1 / num2
    print(f"o resultado de {num1} / {num2} é {resultado}")
    
 else: 
    print("operaçao invalida, tente novamente!") #nessa parte é pra caso o usuario digite uma operaçao que nao esteja entre as 4 que eu coloquei

 continuar = input("deseja realizar outra operaçao? (s/n):")

print("ate a proxima!") #aqui é a mensagem de despedida quando o usuario pensar em encerrar o programa










