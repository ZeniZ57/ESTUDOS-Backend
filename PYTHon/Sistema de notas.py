#Sistema que calcula a média de um aluno e diz se ele foi aprovado, reprovado ou de recuperaçao
continuar = "s"

while continuar == "s":

 media = float(input("digite a nota do aluno:")) #aqui o usuario vai digitar a nota do aluno

 if media >= 7:
    print("aluno aprovado!!")

 elif media >= 6:
    print("aluno de recuperaçao!!")

 else:
    print("aluno reprovado!!")
    continuar = input("quer calcular a média de outro aluno? (s/n)") #aqui o máquina pergunta se o usuario quer continuar calculando a média dos outros alunos

print("obrigado por usar o sistema de notas!") #aqui é uma mensagem de despedida caso o usuario decida encerrar

#Observaçao: se a nota do aluno for 7 ou mais, o programa vai dizer que ele foi aprovado e pode passar para a proxima nota de outro aluno (isso tambem vale pra quem ficou de recuperaçao), caso a nota for baixa, o programa pergunta se quer continuar calculando a média dos outros alunos, e se o usuario digitar "s" ele continua, mas se digitar "n" ele para o programa, e a mensagem de despedida é mostrada
    

