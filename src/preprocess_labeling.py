import os
import json

json_dir = "dataset\\val\\labels\\json"
output_dir = "dataset\\val\\labels\\txt"
os.makedirs(output_dir, exist_ok = True)

class_id = 0

for filename in os.listdir(json_dir):
    json_path = os.path.join(json_dir, filename)
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    img_w = float(data["info"]["width"])
    img_h = float(data["info"]["height"])
    img_filename = data["info"]["filename"][:-4]

    lines = []
    for ann in data.get("annotations", []):
        for bbox in ann["annotation_info"]:
            x_min, y_min, x_max, y_max = map(float, bbox)
            bbox_w = x_max - x_min
            bbox_h = y_max - y_min
            x_center = x_min + bbox_w / 2
            y_center = y_min + bbox_h / 2

            #정규화
            x_center /= img_w
            y_center /= img_h
            bbox_w /= img_w
            bbox_h /= img_h

            lines.append(f"{class_id} {x_center:.6f} {y_center:.6f} {bbox_w:.6f} {bbox_h:.6f}")

        txt_path = os.path.join(output_dir, f"{img_filename}.txt")
        with open(txt_path, "w", encoding="utf-8") as out:
            out.write("\n".join(lines))
