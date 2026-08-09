import cv2

try:
    from insightface.app import FaceAnalysis
except ImportError as exc:
    raise SystemExit("insightface is not installed. Install it with: pip install insightface onnxruntime") from exc

app = FaceAnalysis(name="buffalo_l")
app.prepare(ctx_id=0)

cap = cv2.VideoCapture(0)

print("Press Q to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    faces = app.get(frame)

    for face in faces:
        box = face.bbox.astype(int)
        x1, y1, x2, y2 = box

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(
            frame,
            "Face Detected",
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2,
        )

    cv2.imshow("Jarvis Face Recognition", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()