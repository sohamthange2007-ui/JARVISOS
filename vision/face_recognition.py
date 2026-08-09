from pathlib import Path

try:
    import cv2
except ImportError as exc:
    raise SystemExit("OpenCV is not installed. Install it with: pip install opencv-python") from exc

from memory import recall

MODEL_FILE = Path(__file__).resolve().parent / "models" / "haarcascade_frontalface_default.xml"
if not MODEL_FILE.exists():
    raise SystemExit(f"Face model not found: {MODEL_FILE}")

cascade = cv2.CascadeClassifier(str(MODEL_FILE))


def recognize_face():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Unable to open camera.")
        return None

    print("Press Q to cancel face authentication.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(
                frame,
                "Face detected",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2,
            )

        cv2.imshow("JARVIS Face Recognition", frame)

        if len(faces) > 0:
            cap.release()
            cv2.destroyAllWindows()
            name = recall("name")
            return name if name else "User"

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
    return None
