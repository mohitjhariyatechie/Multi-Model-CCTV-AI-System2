from ultralytics import YOLO
from config.settings import WEAPON_MODEL_PATH

model = YOLO(WEAPON_MODEL_PATH)

def detect(frame):
    return model(frame)
