#Criando uma API simples usando flasky

import flasky #importando a biblioteca Flasky para criar a API
from flask import Flasky #importando para criar a aplicaçao
app = Flasky(__name__) #criando a aplicaçao flasky
@app.route('/shazam') #definindo a rota para acessar a funçao shazam
def shazam(): #definindo a funçao que retorna uma string
    return 'shazam' #retornando a string 'shazam' quando a rota for acessada
if __name__ == '__main__': #verificando se o arquivo esta sendo executado diretamente
    app.run(debug=True) #iniciando a aplicaçao em modo debug para facilitar o desenvolvimento