#Mostra a tabuada do numero que o usuario digitar
num = int(input('Digite um numero: '))
for c in range(1, 11):
    print(f'{num} x {c} = {num * c}')