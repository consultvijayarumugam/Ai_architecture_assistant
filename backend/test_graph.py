from app.database.graph_store import GraphStore

graph = GraphStore()

graph.create_demo_node()

graph.close()