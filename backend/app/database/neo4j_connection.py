from neo4j import GraphDatabase
from app.config import settings


driver = GraphDatabase.driver(
    settings.NEO4J_URI,
    auth=(
        settings.NEO4J_USERNAME,
        settings.NEO4J_PASSWORD
    )
)


def test_connection():

    with driver.session() as session:

        result = session.run(
            "RETURN 'Neo4j Connected Successfully 🚀' AS message"
        )

        return result.single()["message"]