CREATE DATABASE IF NOT EXISTS flask;

USE flask;

CREATE TABLE IF NOT EXIST usuarios (
  id int auto_increment NOT NULL PRIMARY KEY,
  correo VARCHAR(20) NOT NULL,
  password VARCHAR(225) NOT NULL

)
