import cv2
import numpy as np

def replace_background(frame, bg_color=(255,255,255)):
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower = np.array([0, 0, 0])
    upper = np.array([180, 255, 30])
    mask = cv2.inRange(hsv, lower, upper)
    frame[mask > 0] = bg_color
    return frame
