from neo4j import GraphDatabase
from dotenv import load_dotenv
import os

load_dotenv()


class GraphStore:

    def __init__(self):

        self.driver = GraphDatabase.driver(
            os.getenv("NEO4J_URI"),
            auth=(
                os.getenv("NEO4J_USERNAME"),
                os.getenv("NEO4J_PASSWORD")
            )
        )

    def close(self):
        self.driver.close()

    def save_graph(self, graph_data):

        with self.driver.session() as session:

            # Create Nodes
            for entity in graph_data["entities"]:

                session.run(
                    """
                    MERGE (e:Entity {name:$name})
                    SET e.type=$type
                    """,
                    name=entity["name"],
                    type=entity["type"]
                )

            # Create Relationships
            for rel in graph_data["relationships"]:

                query = f"""
                MATCH (a:Entity {{name:$source}})
                MATCH (b:Entity {{name:$target}})
                MERGE (a)-[:{rel["relation"]}]->(b)
                """

                session.run(
                    query,
                    source=rel["source"],
                    target=rel["target"]
                )

        print("Knowledge Graph Updated 🚀")