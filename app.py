from flask import Flask, render_template, Response, jsonify,redirect,url_for
from core.camera import generate_frames, stop_camera, detected_summary
detection_running = False
camera = None

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/video")
def video():
    return Response(generate_frames(),
                    mimetype="multipart/x-mixed-replace; boundary=frame")

@app.route('/start', methods=['POST'])
def start():
    global detection_running
    detection_running = True
    return redirect(url_for('index'))


@app.route('/stop', methods=['POST'])
def stop():
    global detection_running
    detection_running = False
    return redirect(url_for('index'))



if __name__ == "__main__":
    app.run(debug=True)
