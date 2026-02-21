from ultralytics import YOLO
from config.settings import FIRE_MODEL_PATH

model = YOLO(FIRE_MODEL_PATH)

def detect(frame):
    return model(frame)

