 use biblioteca_biblica;
 
 create table frases(
 id int primary key,
 texto text not null,
 referencia varchar (100)
 );
 
 insert into frases
 (id, texto, referencia)
 
 values
 (1, 'Tudo posso naquele que me fortalece', 'Filipenses 4:13'),
 (2, 'Porque para Deus nada é impossivel', 'Lucas 1:37'),
 (3, 'Porque Deus sabe do que precisamos, antes mesmo de pedir', 'Mateus 6:8'),
 (4, 'Ele enxugará dos seus olhos toda a lágrima', 'Apocalipse 21:4'),
 (5, 'No pricipio, Deus criou os céus e a terra', 'Genesis 1:1'),
 (6, 'Não tenha medo. apenas acredite.', 'Marcos 5:36'),
 (7, 'O senhor é o meu pastor, nada me faltará.', 'Salmo 23:1'),
 (8, 'O senhor é a minha força', 'Exodo 15:2'),
 (9, 'Se deus é por nós, quem será contra nós', 'Romanos 8:31'),
 (10, 'O senhor é a minha força e o meu escudo', 'Salmos 28:7'),
 (11, 'Estarei com voces até o fim dos tempos', 'Mateus 28:20'),
 (12, 'O senhor abençoa o trabalho das suas mãos', 'Salmos 128:2'),
 (13, 'Em sua luz, veremos luz', 'Salmo 36:9'),
 (14, 'Entregue suas obras ao senhor, e seus planos serão bem sucedidos', 'Provérbios 16:3');
 
 select * from frases;
 
 
 
 
 
 
 