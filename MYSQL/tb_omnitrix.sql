use omnitrix;

create table aliens(
id int not null auto_increment primary key,
nome varchar(50),
poder varchar(100)
);

insert into aliens
(nome, poder)

values
('chama','controle de fogo'),
('quatro braços','super força'),
('xlr8','super velocidade'),
('besta','garras afiadas'),
('aquatico','respira embaixo da agua'),
('insectoide','voa e solta gosma'),
('feedback','manipulaçao de eletricidade'),
('massa cinzenta','super inteligencia'),
('blitzwolf','onda sonica'),
('cipo selvagem','manipulaçao de plantas'),
('fantasmatico','ficar intangivel'),
('bala de canhao','pode se tornar uma bala de canhao'),
('diamante','materializaçao em diamante'),
('ultra t','melhora veiculos e objetos'),
('idem','clonagem'),
('gigante','ser rapido e lançar laser');

select nome, poder from aliens
where id = 6;



