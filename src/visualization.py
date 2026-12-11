
import networkx as nx
import matplotlib.pyplot as plt


def graph_visualization(scene_graph, image_path):

    # Prepare node labels
    node_labels = {
        node: f"{data['label']}_{node}"
        for node, data in scene_graph.nodes(data=True)
    }

    # Prepare edge labels
    edge_labels = {}

    for source, target, key, data in scene_graph.edges(
        keys=True, data=True
    ):

        pair = (source, target)

        if pair not in edge_labels:
            edge_labels[pair] = []

        edge_labels[pair].append(data["predicate"])

    edge_labels = {
        pair: ", ".join(predicates)
        for pair, predicates in edge_labels.items()
    }

    image = plt.imread(image_path)

    if image.ndim == 3:
        image = image[..., :3].mean(axis=2)

    fig, ax = plt.subplots(figsize=(16, 10))

    ax.imshow(image, cmap="gray", alpha=0.50)



    # Visualize Scene Graph

    pos = {
        node: (data['x_center'], data['y_center'])
        for node, data in scene_graph.nodes(data=True)
    }

    # Draw Scene Graph on Background Image

    nx.draw(
        scene_graph,
        pos,
        ax=ax,
        labels=node_labels,
        with_labels=True,
        node_color="orange",
        node_size=900,
        edge_color="red",
        width=2,
        font_size=9,
        font_weight="bold",
        font_color="black",
        arrows=True,
        arrowsize=15
    )

    nx.draw_networkx_edge_labels(
        scene_graph,
        pos,
        ax=ax,
        edge_labels=edge_labels,
        font_size=7,
        font_color="blue"
    )

    ax.set_title("Scene Graph Visualization")
    ax.axis("off")

    plt.tight_layout()
    plt.savefig("outputs/scene_graph.png", dpi=300, bbox_inches="tight")
    plt.show()


