import cv2
import time
from ultralytics import YOLO
from brain import ask

model = YOLO("yolov8n.pt")


def analyze_scene():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        return "I couldn't access the camera."

    # Give the camera time to warm up
    time.sleep(1)

    frame = None

    # Read several frames and keep the last one
    for _ in range(15):
        ret, frame = cap.read()

    cap.release()

    if not ret or frame is None:
        return "I couldn't capture an image."

    # Optional: save the captured image for debugging
    cv2.imwrite("captured_scene.jpg", frame)

    results = model(frame)

    names = model.names
    detected = {}

    for box in results[0].boxes:
        cls = int(box.cls[0])
        name = names[cls]
        detected[name] = detected.get(name, 0) + 1

    if not detected:
        return (
            "I couldn't recognize any objects. "
            "Please point the camera toward a person, laptop, phone, keyboard, or another object."
        )

    description = []

    for obj, count in detected.items():
        if count == 1:
            description.append(f"one {obj}")
        else:
            description.append(f"{count} {obj}s")

    objects = ", ".join(description)

    prompt = f"""
You are Jarvis.

I detected these objects:

{objects}

Describe the scene naturally in one short sentence.
Do not invent objects that are not listed.
"""

    try:
        answer = ask(prompt)
        return answer
    except Exception:
        return "I can see " + objects + "."