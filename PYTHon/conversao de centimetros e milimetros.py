#Aqui o usuario digita uma medida em metros e o programa converte para centimetros e milimetros
medida = float(input('digite uma medida em metros:'))
cm = medida * 100
mm = medida * 1000

print('a medida de {} metros corresponde a {} centimetros e {} milimetros'.format(medida, cm, mm))