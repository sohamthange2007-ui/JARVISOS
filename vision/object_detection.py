import cv2

try:
    from ultralytics import YOLO
except ImportError as exc:
    raise SystemExit("ultralytics is not installed. Install it with: pip install ultralytics") from exc

# Load YOLOv8 Nano model (downloads automatically the first time)
model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
if not cap.isOpened():
    raise SystemExit("Could not open the webcam.")

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

cv2.namedWindow("Jarvis Object Detection", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Jarvis Object Detection", 900, 600)

print("Press Q to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame, stream=False)
    annotated = results[0].plot()

    cv2.imshow("Jarvis Object Detection", annotated)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()