
import json
import os

def save_results(object_list, relations, image_path):

    results = {
        "image_path": image_path,
        "objects": object_list,
        "relationships": relations
    }

    os.makedirs("outputs", exist_ok=True)

    with open("outputs/results.json", "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)


def save_query_results(target_label, direction, query_results):

    results = {
        "query": {
            "target": target_label,
            "direction": direction
        },
        "results": query_results
    }

    os.makedirs("outputs", exist_ok=True)

    with open("outputs/query_results.json", "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)
