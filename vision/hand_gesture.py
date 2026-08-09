import cv2
from mediapipe.tasks.python import vision
from mediapipe.tasks.python.vision import HandLandmarkerOptions
from mediapipe.tasks.python.vision import HandLandmarker
from mediapipe.tasks.python.vision import HandLandmarksConnections
from mediapipe.tasks.python.vision import HandLandmarkerResult

# Configure the hand landmarker.
hand_landmarker = HandLandmarker.create_from_options(
    HandLandmarkerOptions(
        max_num_hands=1,
        min_hand_detection_confidence=0.7,
        min_tracking_confidence=0.7,
        running_mode=vision.HandLandmarkerOptions.RunningMode.VIDEO,
    )
)

cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = vision.Image(image_format=vision.ImageFormat.SRGB, data=rgb)
    results = hand_landmarker.detect(mp_image)

    if results.hand_landmarks:
        for hand_landmarks in results.hand_landmarks:
            for connection in HandLandmarksConnections.RICH_CONTACT_HAND_CONNECTIONS:
                start_idx = connection[0]
                end_idx = connection[1]
                start = hand_landmarks.landmarks[start_idx]
                end = hand_landmarks.landmarks[end_idx]
                h, w, _ = frame.shape
                start_pt = (int(start.x * w), int(start.y * h))
                end_pt = (int(end.x * w), int(end.y * h))
                cv2.line(frame, start_pt, end_pt, (0, 255, 0), 2)
            for landmark in hand_landmarks.landmarks:
                h, w, _ = frame.shape
                x, y = int(landmark.x * w), int(landmark.y * h)
                cv2.circle(frame, (x, y), 5, (0, 0, 255), -1)

    cv2.imshow("JARVIS Hand Tracking", frame)
    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()