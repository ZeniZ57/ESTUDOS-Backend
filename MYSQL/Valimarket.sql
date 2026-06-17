CREATE DATABASE valimarket;
USE valimarket;

-- Tabela para armazenar os estabelecimentos (Empresas)
CREATE TABLE empresas (
    id_empresa INT PRIMARY KEY AUTO_INCREMENT,
    nome_fantasia VARCHAR(100) NOT NULL,
    cnpj VARCHAR(18) UNIQUE NOT NULL,
    email VARCHAR(100),
    cidade VARCHAR(50),
    bairro VARCHAR(50)
);

-- Tabela para os produtos próximos ao vencimento
CREATE TABLE produtos (
    id_produto INT PRIMARY KEY AUTO_INCREMENT,
    id_empresa INT,
    nome_produto VARCHAR(100) NOT NULL,
    preco_original DECIMAL(10, 2),
    preco_promocional DECIMAL(10, 2) NOT NULL,
    data_validade DATE NOT NULL,
    quantidade INT DEFAULT 1,
    FOREIGN KEY (id_empresa) REFERENCES empresas(id_empresa)
);

-- Tabela para simular o interesse dos clientes/pedidos
CREATE TABLE reservas (
    id_reserva INT PRIMARY KEY AUTO_INCREMENT,
    id_produto INT,
    nome_cliente VARCHAR(100),
    data_reserva TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status_reserva ENUM('Pendente', 'Retirado', 'Cancelado') DEFAULT 'Pendente',
    FOREIGN KEY (id_produto) REFERENCES produtos(id_produto)
);

INSERT INTO empresas (nome_fantasia, cnpj, email, cidade, bairro) 
VALUES ('Serasa', '12345678000199', 'serasa12@email.com', 'Osasco', 'Rua maria bonita,234');

select * from empresas;