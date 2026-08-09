import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

running = False


def start_live_vision():
    global running

    running = True

    cap = cv2.VideoCapture(0)

    while running:

        success, frame = cap.read()

        if not success:
            break

        results = model(frame)

        annotated = results[0].plot()

        cv2.imshow("JARVIS Vision", annotated)

        if cv2.waitKey(1) == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


def stop_live_vision():
    global running
    running = False