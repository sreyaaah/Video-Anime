import cv2
import numpy as np
import onnxruntime as ort

# Load the AnimeGANv2 model
session = ort.InferenceSession("models/animeganv2.onnx", providers=["CPUExecutionProvider"])

def human_to_anime(frame):
    img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    img_rgb = cv2.resize(img_rgb, (512, 512))
    img_rgb = img_rgb.astype(np.float32) / 127.5 - 1.0
    img_rgb = np.transpose(img_rgb, (2, 0, 1))
    img_rgb = np.expand_dims(img_rgb, axis=0)

    out = session.run(None, {session.get_inputs()[0].name: img_rgb})[0][0]
    out = np.transpose(out, (1, 2, 0))
    out = ((out + 1.0) * 127.5).astype(np.uint8)
    out = cv2.cvtColor(out, cv2.COLOR_RGB2BGR)
    out = cv2.resize(out, (frame.shape[1], frame.shape[0]))
    return out
