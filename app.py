from flask import Flask, render_template, request, send_file
import os, cv2, ffmpeg, uuid
import numpy as np
from utils.anime_transform import human_to_anime
from utils.background_replace import replace_background
from utils.video_utils import extract_audio, trim_video, combine_audio

app = Flask(__name__)
UPLOAD_FOLDER = "static/output"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_video():
    file = request.files['video']
    filename = f"{uuid.uuid4()}.mp4"
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    file.save(filepath)

    # Step 1: Extract and process frames
    cap = cv2.VideoCapture(filepath)
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    frames = []
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frame = human_to_anime(frame)
        frame = replace_background(frame)
        frames.append(frame)
    cap.release()

    # Step 2: Write transformed video
    out_path = os.path.join(UPLOAD_FOLDER, f"anime_{filename}")
    h, w, _ = frames[0].shape
    out = cv2.VideoWriter(out_path, cv2.VideoWriter_fourcc(*'mp4v'), fps, (w, h))
    for f in frames:
        out.write(f)
    out.release()

    # Step 3: Extract, combine audio & trim
    audio_path = os.path.join(UPLOAD_FOLDER, f"audio_{filename}.mp3")
    extract_audio(filepath, audio_path)
    combined_path = combine_audio(out_path, audio_path)
    final_path = trim_video(combined_path, 0, 30)

    return send_file(final_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
