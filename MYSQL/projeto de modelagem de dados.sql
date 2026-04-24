use gestao_alimentos;

create table alimentos(
id_alimento int auto_increment primary key,
nome_alimento varchar(100) not null,
data_validade date not null,
id_local int,
foreign key (id_local) references
locais_armazenados(id_local)
);


insert into locais_armazenados
(nome_local)
values
('Geladeira'), ('Despensa'), ('Frutifera'), ('Freezer');



insert into alimentos
(nome_alimento, data_validade, quantidade, id_local)

values
('Feijão', '2026-04-17', '4', '1');

select * from alimentos;


