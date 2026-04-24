use cadastro; 

create table if not exists cursos(
nome varchar(30) not null unique, 
descricao text, 
carga int unsigned, 
totaulas int, 
ano year default '2016' 
)default charset = utf8; 

insert into cursos 
(idcurso, nome, descricao, carga, totaulas, ano)

values   
('1', 'HTML4', 'Curso de html5', '40', '37', '2014'),
('2', 'Algoritmos', 'Logica de programaçao', '20', '15', '2014'),
('3', 'Photoshop', 'Dicas de photoshop cc', '10', '8', '2014'),
('4', 'PGP', 'Curso de php para iniciantes', '40', '20', '2010'),
('5', 'Jarva', 'Introduçao a linguagem java', '10', '29', '2000'),
('6', 'Mysql', 'Banco de dados Mysql', '30', '15', '2016'),
('7', 'Word', 'Curso completo de word', '40', '30', '2016'),
('8', 'Sapateado', 'Danças ritmicas', '40', '30', '2018'),
('9', 'Cozinha arabe', 'Aprenda a fazer kibe', '40', '30', '2018'),
('10', 'Youtuber', 'Gerar polemica e ganhar inscritos', '5', '2', '2018');

update cursos   #aqui eu atualizei os dados da tabela cursos, onde o idcurso é igual a 5, ou seja, eu atualizei o curso de jarva para java, com carga horaria de 40 horas e total de aulas de 29 aulas
set nome = 'Java', carga = '40', totaulas = '29'
where idcurso = '5';


select * from cursos; #aqui eu selecionei todos os dados da tabela cursos para verificar se os dados foram inseridos corretamente
