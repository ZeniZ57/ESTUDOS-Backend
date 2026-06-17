#Mostra o dobro, Triplo e Raiz Quadrada do numero que o usuario digitar
p = int(input("Digite um numero:"))
d = p * 2
t = p * 3
r = p ** 0.5
print("O dobro de {} é {}, o triplo é {} e a raiz quadrada é {:.2f}".format(p, d, t, r))