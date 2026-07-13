from ultralytics import YOLO
import cv2
import os

# ---------------------------------------------------
# Load Trained Model
# ---------------------------------------------------

MODEL_PATH = "models/best.pt"

model = YOLO(MODEL_PATH)


# ---------------------------------------------------
# Detection Function
# ---------------------------------------------------

def detect_potholes(image_path):

    results = model(image_path)

    result=results[0]

    image_height, image_width = result.orig_shape
    image_area = image_width * image_height

    boxes = result.boxes

    detections = []

    annotated_image = result.plot()

    output_path = "output/detected_image.jpg"

    os.makedirs("output", exist_ok=True)

    cv2.imwrite(output_path, annotated_image)

    for box in boxes:

        x1, y1, x2, y2 = box.xyxy[0].tolist()

        confidence = float(box.conf[0])

        class_id = int(box.cls[0])

        width = x2 - x1
        height = y2 - y1

        box_area = width * height
        area_percentage = (box_area / image_area) * 100

        detections.append({

            "hazard": "Pothole",

            "bbox": [x1, y1, x2, y2],

            "width": width,

            "height": height,

            "box_area": box_area,

            "area_percentage": area_percentage,

            "confidence": confidence,

            "class_id": class_id

            

        })

    return {

        "detections": detections,

        "annotated_image": output_path,

        "count": len(detections)

    }