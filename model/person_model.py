from ultralytics import YOLO
from config.settings import PERSON_MODEL_PATH

model = YOLO(PERSON_MODEL_PATH)

def detect(frame):
    return model.track(frame, persist=True, classes=[0])
