import cv2
import os

SAVE_DIR = "vision/faces/soham"
os.makedirs(SAVE_DIR, exist_ok=True)

cap = cv2.VideoCapture(0)

count = 0

print("Press SPACE to save a photo.")
print("Press Q to quit.")

while True:

    ret, frame = cap.read()

    if not ret:
        break

    cv2.imshow("Capture Face", frame)

    key = cv2.waitKey(1)

    if key == ord(" "):
        filename = os.path.join(SAVE_DIR, f"{count}.jpg")
        cv2.imwrite(filename, frame)
        print("Saved:", filename)
        count += 1

    elif key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()