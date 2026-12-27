CREATE DATABASE IF NOT EXISTS chess_db;
USE chess_db;

CREATE TABLE IF NOT EXISTS games (
id INT AUTO_INCREMENT PRIMARY KEY,
white_rating INT NOT NULL,
black_rating INT NOT NULL,
opening VARCHAR(100) NOT NULL,
turns INT NOT NULL,
winner VARCHAR(10) NOT NULL
);


CREATE USER IF NOT EXISTS 'chess'@'localhost' IDENTIFIED BY 'chess123';
GRANT ALL ON chess_db.* TO 'chess'@'localhost';