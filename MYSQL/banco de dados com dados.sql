use cadastro;

create table pessoas(
id int not null auto_increment,
nome varchar (30) not null, 
nascimento date, 
sexo enum('M','F'),
peso decimal (5,2),
altura decimal (3,2),
nacionalidade varchar (20) default 'Brasil',
primary key(id)
) default charset = utf8;

insert into pessoas
(nome, nascimento, sexo, peso, altura, nacionalidade)

values
('ana', '2010-10-29', 'F', '64.78', '1.65', 'Brasil'),
('paulo', '2008-09-25', 'M', '78.90', '1.70', 'França'),
('maria', '2006-05-01', 'F', '59.10', '1.50', 'portugal'),
('pedro', '2007-11-27', 'M', '70.54', '1.80', 'mexico');

select p.nome, c.nome, c.ano from pessoas as p join cursos as c

on c.idcurso = p.cursopreferido;

alter table pessoas
add foreign key (cursopreferido)
references cursos(idcurso) ;

update pessoas set cursopreferido = '6' where id = '2';


 select * from pessoas;