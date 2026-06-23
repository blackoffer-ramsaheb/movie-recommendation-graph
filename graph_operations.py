def create_user(tx, name):

    tx.run(
        """
        MERGE (u:User {name:$name})
        """,
        name=name
    )

def create_movie(tx, title):

    tx.run(
        """
        MERGE (m:Movie {title:$title})
        """,
        title=title
    )

def add_like(tx, user, movie):

    tx.run(
        """
        MATCH (u:User {name:$user})

        MATCH (m:Movie {title:$movie})

        MERGE (u)-[:LIKES]->(m)
        """,
        user=user,
        movie=movie
    )

def recommend_movies(tx, username):

    result = tx.run(
        """
        
        MATCH (u:User {name:$username})
              -[:LIKES]->
              (m:Movie)
              <-[:LIKES]-
              (other:User)

        MATCH (other)
              -[:LIKES]->
              (recommended:Movie)

        WHERE NOT EXISTS {
            MATCH (u)-[:LIKES]->(recommended)
        }

        RETURN DISTINCT recommended.title AS title
        
        """,
        username=username
    )

    return [record["title"] for record in result]