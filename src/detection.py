
from ultralytics import YOLO


def detect_objects(image_path, model_path="yolov8n.pt"):

    model = YOLO(model_path)
    results = model(image_path)

    result = results[0]
    boxes = result.boxes

    xyxy_list = boxes.xyxy.tolist()
    conf_list = boxes.conf.tolist()
    cls_list = boxes.cls.tolist()
    names = result.names

    object_list = []

    for i in range(len(cls_list)):
        object_list.append({
            "id": i,
            "label": names[int(cls_list[i])],
            "confidence": conf_list[i],
            "bbox": xyxy_list[i]
        })

    return object_list
