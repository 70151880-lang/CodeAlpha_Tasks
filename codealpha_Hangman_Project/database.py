import mysql.connector
from mysql.connector import Error
from db_config import DB_CONFIG


def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


def get_or_create_player(cursor, player_name):

    cursor.execute(
        "SELECT id FROM players WHERE name = %s",
        (player_name,)
    )

    result = cursor.fetchone()

    if result:
        return result[0]

    cursor.execute(
        "INSERT INTO players (name) VALUES (%s)",
        (player_name,)
    )

    return cursor.lastrowid


def save_game(player_name, word, won, wrong_guesses, guessed_letters):

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        player_id = get_or_create_player(
            cursor,
            player_name
        )

        cursor.execute(
            """
            INSERT INTO games
                (player_id, word, won, wrong_guesses, guessed_letters)
            VALUES
                (%s, %s, %s, %s, %s)
            """,
            (
                player_id,
                word,
                won,
                wrong_guesses,
                ",".join(guessed_letters)
            )
        )

        connection.commit()

        print("Game result saved to MySQL database.")

    except Error as error:

        print("Database error:", error)

        print("The game itself still completed successfully.")

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()