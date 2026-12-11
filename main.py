
# Import project modules
from src.detection import detect_objects
from src.relationships import center_calc, extract_relationships
from src.graph_builder import build_scene_graph
from src.visualization import graph_visualization
from src.graph_queries import find_object
from src.save_results import save_results, save_query_results


# Set image path
image_path = "data/images/img2.jpg"


# Detect objects in the image
object_list = detect_objects(image_path)


# Calculate object centers
center_calc(object_list)


# Extract spatial relationships
relations = extract_relationships(object_list)


# Save objects and relationships
save_results(object_list, relations, image_path)


# Build the scene graph
scene_graph = build_scene_graph(object_list, relations)


# Visualize the scene graph
graph_visualization(scene_graph, image_path)


# Run a graph query
query_results = find_object(scene_graph, "cup", "right_of")


# Save query results
save_query_results("cup", "right_of", query_results)
