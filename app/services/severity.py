def calculate_visual_condition_score(detections, image_height, image_width):
    # Prototype heuristic only; not a certified pavement condition index.
    if not detections:
        return 0.0
    image_area = max(image_height * image_width, 1)
    weights = {0: 1.0, 1: 1.0, 2: 1.4, 3: 1.6}
    weighted_area = 0.0
    for item in detections:
        box = item["bbox"]
        area = max(0, box["x2"] - box["x1"]) * max(0, box["y2"] - box["y1"])
        weighted_area += (area / image_area) * weights.get(item["class_id"], 1.0)
    score = 100 * (1 - 2.718281828 ** (-4 * weighted_area))
    return round(max(0.0, min(100.0, score)), 2)
