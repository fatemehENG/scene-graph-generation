
import networkx as nx


def build_scene_graph(object_list, relations):
    
    scene_graph = nx.MultiDiGraph()

    # Add Nodes
    for obj in object_list:
        scene_graph.add_node(
            obj["id"],
            label=obj["label"],
            confidence=obj["confidence"],
            bbox=obj["bbox"],
            x_center= obj["x_center"],
            y_center= obj["y_center"]
        )

    # Add Edges
    for edge in relations:
        scene_graph.add_edge(
            edge["subject"],
            edge["object"],
            predicate=edge["predicate"]
        )

    return scene_graph 
