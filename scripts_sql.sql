-- Script para criar o banco rapidamente
CREATE DATABASE IF NOT EXISTS senai;
USE senai;

CREATE TABLE IF NOT EXISTS estudante (
    matricula CHAR(5) NOT NULL PRIMARY KEY,
    nome VARCHAR(100)
);

CREATE USER IF NOT EXISTS 'senai'@'localhost' IDENTIFIED BY '1234';
GRANT ALL PRIVILEGES ON senai.* TO 'senai'@'localhost';
FLUSH PRIVILEGES;