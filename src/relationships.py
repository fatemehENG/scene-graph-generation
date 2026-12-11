
import math


def center_calc(obj_list):

    for obj in obj_list:
        bbx = obj["bbox"]

        obj["x_center"] = (bbx[0] + bbx[2]) / 2
        obj["y_center"] = (bbx[1] + bbx[3]) / 2

    return obj_list


def extract_relationships(object_list):

    relations = []

    for i in range(len(object_list)):
        for j in range(i + 1, len(object_list)):

            obj1 = object_list[i]
            obj2 = object_list[j]

            box1 = obj1["bbox"]
            box2 = obj2["bbox"]

            # Overlapping
            overlap_x = box1[0] < box2[2] and box1[2] > box2[0]
            overlap_y = box1[1] < box2[3] and box1[3] > box2[1]

            if overlap_x and overlap_y:
                relations.append({
                    "subject": obj1["id"],
                    "predicate": "overlapping",
                    "object": obj2["id"]
                })

            # Near
            distance = math.sqrt(
                (obj1["x_center"] - obj2["x_center"])**2 +
                (obj1["y_center"] - obj2["y_center"])**2
            )

            if distance < 100:
                relations.append({
                    "subject": obj1["id"],
                    "predicate": "near",
                    "object": obj2["id"]
                })

            # Horizontal relationships
            if box1[2] < box2[0]:
                relations.append({
                    "subject": obj1["id"],
                    "predicate": "left_of",
                    "object": obj2["id"]
                })

            elif box1[0] > box2[2]:
                relations.append({
                    "subject": obj1["id"],
                    "predicate": "right_of",
                    "object": obj2["id"]
                })

            # Vertical relationships
            if box1[3] < box2[1]:
                relations.append({
                    "subject": obj1["id"],
                    "predicate": "above",
                    "object": obj2["id"]
                })

            elif box1[1] > box2[3]:
                relations.append({
                    "subject": obj1["id"],
                    "predicate": "below",
                    "object": obj2["id"]
                })

    return relations
