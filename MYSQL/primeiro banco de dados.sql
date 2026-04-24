use cadastro; #seleciona o banco de dados cadastrado 
create table pessoas (
nome varchar(30), #varchar é um tipo de dado que armazena caracteres, aqui usei para armazenar até 30 caracteres
idade tinyint, #tinyint é um tipo de dado que armazena números inteiros 
sexo char(1), #char é um tipo de dado que armazena caracteres, aqui usei para armazenar apenas um caractere
altura float, #float é um tipo de dado que armazena números decimais, aqui usei para armazenar a altura do individuo
peso float, #float é um tipo de dado que armazena números decimais, aqui usei para armazenar o peso do individuo
nacionalidade varchar(20) #varchar é um tipo de dado que armazena caracteres, aqui usei para armazenar até 20 caracteres
);
describe pessoas;


