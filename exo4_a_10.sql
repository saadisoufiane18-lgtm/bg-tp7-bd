-- TP7 : requêtes SQL des exercices 4 à 10 (client MySQL en ligne de commande)
-- Connexion : mysql --user root --password      (mot de passe : pass_root)

-- Exercice 4 : création de la base de données (vu dans le slide 39, ch.7 Base de données)
CREATE DATABASE db_persons;

-- Exercice 5 : liste des bases de données
SHOW DATABASES;

-- Exercice 6 : création de la table person (vu dans le slide 39, ch.7 Base de données)
USE db_persons;
CREATE TABLE person (
    id     INT PRIMARY KEY,   -- clé primaire
    nom    VARCHAR(20),
    prenom VARCHAR(20),
    points FLOAT
);

-- Exercice 7 : consultation des tables
USE db_persons;
SHOW TABLES;

-- Exercice 8 : lire le contenu d'une table (vu dans le slide 46, ch.7 Base de données)
-- la table city appartient à la base d'exemple world
USE world;
SELECT * FROM city;
SELECT * FROM city LIMIT 5;      -- seulement les 5 premières lignes
SELECT name FROM city LIMIT 5;   -- seulement la colonne name

-- Exercice 9 : afficher la structure d'une table
USE db_persons;
DESCRIBE person;

-- Exercice 10 : CRUD sur une table (vu dans le slide 46, ch.7 Base de données)
INSERT INTO person VALUES(1,"JOHN","DOE",15);
SELECT * FROM person;
INSERT INTO person VALUES(2,"BOB","CARLTON",9);
SELECT * FROM person;
SELECT NOM, PRENOM FROM person;
DELETE FROM person WHERE id=2;
SELECT * FROM person;
UPDATE person SET points=18 WHERE id=1;
SELECT * FROM person;
