from database import Neo4jConnection

from graph_operations import (
    create_user,
    create_movie,
    add_like,
    recommend_movies
)

URI = "bolt://localhost:7687"

USERNAME = "neo4j"

PASSWORD = "Ramsaheb123"


conn = Neo4jConnection(
    URI,
    USERNAME,
    PASSWORD
)


with conn.driver.session() as session:

    # Users

    users = [
    "Tom",
    "Jerry",
    "Mike",
    "David",
    "Sarah",
    "Emma",
    "John"
]

    for user in users:
        session.execute_write(create_user, user)

    # Movies

    movies = [
    "Inception",
    "Interstellar",
    "Avatar",
    "Titanic",
    "The Matrix",
    "Joker",
    "Oppenheimer",
    "The Dark Knight",
    "Fight Club",
    "Shutter Island"
]

    for movie in movies:
        session.execute_write(create_movie, movie)

    # Relationships

    likes = [

        ("Tom", "Inception"),
        ("Tom", "Interstellar"),
        ("Tom", "The Matrix"),

        ("Jerry", "Interstellar"),
        ("Jerry", "Avatar"),
        ("Jerry", "Oppenheimer"),

        ("Mike", "Avatar"),
        ("Mike", "Titanic"),
        ("Mike", "Joker"),

        ("David", "Inception"),
        ("David", "The Dark Knight"),
        ("David", "Oppenheimer"),

        ("Sarah", "Titanic"),
        ("Sarah", "Avatar"),
        ("Sarah", "Fight Club"),

        ("Emma", "Interstellar"),
        ("Emma", "Shutter Island"),
        ("Emma", "The Matrix"),

        ("John", "Joker"),
        ("John", "The Dark Knight"),
        ("John", "Fight Club")

    ]

    for user, movie in likes:
        session.execute_write(
            add_like,
            user,
            movie
        )


with conn.driver.session() as session:

    recommendations = session.execute_read(
        recommend_movies,
        "Tom"
    )

    print("\nRecommended Movies For Tom:\n")

    for movie in recommendations:
        print(movie)


conn.close()