
def find_object(scene_graph,target_label, direction):

    result=[]
    result_inv=[]
    target_nodes=[]
    for node, data in scene_graph.nodes(data= True):
        if data["label"]== target_label:
            target_nodes.append(node)      

    inverse_direction = {
        "right_of": "left_of",
        "left_of": "right_of",
        "above": "below",
        "below": "above"
    }

    for source, target, key, data in scene_graph.edges(keys=True, data=True):
        if target in target_nodes and data["predicate"]==direction:
            result.append(source)
        if source in target_nodes and data["predicate"]== inverse_direction[direction]:
            result.append(target)
    result = list(dict.fromkeys(result))

    result = [ {
        "id": node,
        "label": scene_graph.nodes[node]["label"]
                      } for node in result]
    
    
    return result