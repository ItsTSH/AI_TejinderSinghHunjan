import networkx as nx

# Directed graph
G = nx.DiGraph()

# Nodes (concepts)
G.add_node("GIS", definition="Geographic Information Systems: used to store and analyze spatial data.",
           key_points=["Stores spatial data", "Analyzes maps", "Supports decision-making"],
           examples=["ArcGIS", "QGIS"])

G.add_node("Remote Sensing", definition="Collecting data from satellite or aerial sensors.",
           key_points=["Detects features", "Used in GIS"],
           examples=["Landsat", "Sentinel"])

G.add_node("Space Tech", definition="Technologies related to space exploration and satellites.",
           key_points=["Satellite communication", "Rocket launch"],
           examples=["Falcon 9", "Hubble Telescope"])

G.add_node("DSA", definition="Data Structures & Algorithms: fundamental programming concepts.",
           key_points=["Array, Linked List, Tree", "Sorting & Searching"],
           examples=["Merge Sort", "Binary Search Tree"])

# Edges (relations)
G.add_edge("GIS", "Remote Sensing", relation="uses")
G.add_edge("GIS", "Space Tech", relation="related")
G.add_edge("Remote Sensing", "GIS", relation="used_in")
G.add_edge("Space Tech", "GIS", relation="related")

# Retrieval function
def get_concept(concept_name):
    if concept_name not in G:
        return None
    node_data = G.nodes[concept_name]
    related = list(G.successors(concept_name))
    return {
        "name": concept_name,
        "definition": node_data.get("definition", ""),
        "key_points": node_data.get("key_points", []),
        "examples": node_data.get("examples", []),
        "related": related
    }