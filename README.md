# Neo4j Movie Recommendation Graph

## Project Overview

This project demonstrates how to use Neo4j Graph Database with Python to build a simple movie recommendation system.

The system stores users, movies, and their relationships in a graph database. Based on common movie preferences between users, the application recommends new movies that a user may like.

---

## Technologies Used

* Python
* Neo4j Graph Database
* Cypher Query Language
* Neo4j Python Driver

---

## Project Structure

```text
neo4j_movie_graph/

├── database.py
├── graph_operations.py
├── main.py
├── requirements.txt
└── README.md
```

---

## Graph Model

### Nodes

* User
* Movie

### Relationships

```text
(User)-[:LIKES]->(Movie)
```

Example:

```text
Tom ----LIKES----> Inception
Jerry ----LIKES----> Avatar
```

---

## Features

* Create User Nodes
* Create Movie Nodes
* Create Relationships
* Query Graph Data
* Generate Movie Recommendations
* Demonstrate Neo4j and Cypher Integration with Python

---

## Installation

### Clone Repository

```bash
git clone <repository_url>
cd neo4j_movie_graph
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Neo4j Configuration

Update the following values in `main.py`:

```python
URI = "bolt://localhost:7687"
USERNAME = "neo4j"
PASSWORD = "your_password"
```

Make sure the Neo4j instance is running before executing the project.

---

## Running the Project

```bash
python main.py
```

---

## Sample Output

```text
Recommended Movies:

Avatar
Titanic
```

---

## Cypher Queries Used

### Create User

```cypher
MERGE (u:User {name:$name})
```

### Create Movie

```cypher
MERGE (m:Movie {title:$title})
```

### Create Relationship

```cypher
MATCH (u:User {name:$user})
MATCH (m:Movie {title:$movie})
MERGE (u)-[:LIKES]->(m)
```

### View Entire Graph

```cypher
MATCH (n)
RETURN n
```

### View Relationships

```cypher
MATCH (u)-[r:LIKES]->(m)
RETURN u,r,m
```

---

## Recommendation Logic

The recommendation engine identifies users with similar movie preferences and suggests movies liked by those users that the target user has not watched yet.

Example:

```text
Tom likes Inception
Jerry likes Inception
Jerry likes Avatar

Recommendation:
Avatar
```

---

## Learning Outcomes

* Understanding Graph Databases
* Working with Nodes and Relationships
* Writing Cypher Queries
* Connecting Neo4j with Python
* Building a Recommendation System using Graph Traversal

---

## Author

Ramsaheb Prasad

Pre-Joining Training Assignment
