"""Thin wrapper around Ultralytics YOLO: model loading and person detection."""

import os
import cv2
from ultralytics import YOLO


def detect(frame, model, detection_threshold, rect_color):
    """Detect persons in `frame` and draw their boxes on it (in place).

    Args:
        frame: BGR image, modified in place.
        model: a loaded YOLO model (see `load_model`).
        detection_threshold: minimum confidence for a detection to be kept.
        rect_color: BGR color of the boxes.

    Returns:
        True if at least one person was found.
    """
    # Get class names
    class_names = model.names
    people_found = False
    result = model (frame, save=False, verbose=False) ## Inference

    if len (result[0]): # If at least one object has been detected
        for i in range (len (result[0].boxes.xyxy)): # Iterate over the objects in a single image
            cls_idx = result[0].boxes.cls[i]
            cls_name = class_names[int (cls_idx)]
            if cls_name != 'person' or result[0].boxes.conf[i] < detection_threshold : continue
            people_found = True

            x1, y1, x2, y2 = map(int, result[0].boxes.xyxy[i].tolist())
            cv2.rectangle(frame, (x1, y1), (x2, y2), rect_color, 2)

    return people_found

# Model weights in <repo>/models. Missing official weights are downloaded by Ultralytics on first use.
MODELS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'models')
models = {'YOLOv9 Tiny': 'yolov9t.pt', 'YOLOv10 Nano' : 'yolov10n.pt', 'YOLOv10 Small' : 'yolov10s.pt', 'YOLOv10 Medium' : 'yolov10m.pt', 'YOLOv10 Big' : 'yolov10b.pt', 'YOLOv10 Large' : 'yolov10l.pt', 'YOLOv10 Extra Large' : 'yolov10x.pt'}
def load_model (model_name='YOLOv9 Tiny'):
    """Load the YOLO model called `model_name` (a key of `models`)."""
    return YOLO (os.path.join(MODELS_DIR, models[model_name]))
