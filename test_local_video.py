import cv2
import os
from utils.anime_transform import human_to_anime

input_path = "input/video.mp4"
output_path = "output/anime_video.mp4"

os.makedirs("output", exist_ok=True)

cap = cv2.VideoCapture(input_path)
fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

# Optional: Reduce FPS and resolution for faster processing
target_fps = 10
scale = 0.5

out = cv2.VideoWriter(
    output_path,
    cv2.VideoWriter_fourcc(*"mp4v"),
    target_fps,
    (int(width * scale), int(height * scale))
)

print("🎬 Processing video...")

frame_interval = int(fps / target_fps)
count = 0
processed = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    if count % frame_interval == 0:
        small = cv2.resize(frame, (int(width * scale), int(height * scale)))
        anime_frame = human_to_anime(small)
        out.write(anime_frame)
        processed += 1

        # 🔹 Show progress
        print(f"Processed {processed}/{frame_count//frame_interval} frames", end="\r")

    count += 1

cap.release()
out.release()
print("\n✅ Anime-style video saved at:", output_path)
