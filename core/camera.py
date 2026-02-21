camera_running = False
detected_summary = {
    "person": 0,
    "fire": 0,
    "weapon": 0
}

import cv2
from services.detection_service  import run_all_models
from services.alert_service import save_alert

cap = cv2.VideoCapture(0)

def generate_frames():
    global camera_running, detected_summary

    camera_running = True
    detected_summary = {"person": 0, "fire": 0, "weapon": 0}

    while camera_running:
        success, frame = cap.read()
        if not success:
            break

        results = run_all_models(frame)

        # PERSON
        for r in results["person"]:
            boxes = r.boxes
            if boxes.id is not None:
                for box in boxes:
                    detected_summary["person"] += 1
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    cv2.rectangle(frame, (x1,y1), (x2,y2), (0,255,0), 2)

        # FIRE
        for r in results["fire"]:
            for box in r.boxes:
                detected_summary["fire"] += 1
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cv2.rectangle(frame, (x1,y1), (x2,y2), (0,0,255), 2)

        # WEAPON
        for r in results["weapon"]:
            for box in r.boxes:
                detected_summary["weapon"] += 1
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cv2.rectangle(frame, (x1,y1), (x2,y2), (255,0,0), 2)

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

def stop_camera():
    global camera_running
    camera_running = False
    return detected_summary
