CREATE DATABASE IF NOT EXISTS hangman_db;

USE hangman_db;


-- TABLE 1: PLAYERS
CREATE TABLE IF NOT EXISTS players (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- TABLE 2: GAMES
CREATE TABLE IF NOT EXISTS games (
    id INT AUTO_INCREMENT PRIMARY KEY,

    player_id INT NOT NULL,

    word VARCHAR(100) NOT NULL,

    won BOOLEAN NOT NULL,

    wrong_guesses INT NOT NULL,

    guessed_letters VARCHAR(255),

    played_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (player_id)
        REFERENCES players(id)
        ON DELETE CASCADE
);


-- Example player
INSERT INTO players (name)
VALUES ('Demo Player');


-- Example game
INSERT INTO games
    (player_id, word, won, wrong_guesses, guessed_letters)
VALUES
    (1, 'python', TRUE, 2, 'p,y,t,h,o,n');


-- Show players
SELECT * FROM players;


-- Show games
SELECT * FROM games;


-- Show players and their games together
SELECT
    games.id AS game_id,
    players.name AS player_name,
    games.word,
    games.won,
    games.wrong_guesses,
    games.guessed_letters,
    games.played_at

FROM games

JOIN players
    ON games.player_id = players.id;