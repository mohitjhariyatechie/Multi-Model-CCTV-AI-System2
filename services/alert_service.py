import os
import time
import cv2
from config.settings import ALERT_FOLDER

if not os.path.exists(ALERT_FOLDER):
    os.makedirs(ALERT_FOLDER)

def save_alert(frame, label):
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    filename = f"{ALERT_FOLDER}/{label}_{timestamp}.jpg"
    cv2.imwrite(filename, frame)
    print(f"[ALERT SAVED] {filename}")
