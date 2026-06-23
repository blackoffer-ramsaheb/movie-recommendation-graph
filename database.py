from neo4j import GraphDatabase

class Neo4jConnection:
    def __init__(self, uri, username, password):
        self.driver = GraphDatabase.driver(
            uri,
            auth = (username, password)
        )

    def close(self):
        self.driver.close()

