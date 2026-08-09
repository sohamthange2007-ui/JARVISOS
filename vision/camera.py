import cv2


def open_camera():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("❌ Could not open camera.")
        return

    print("📷 Camera started.")
    print("Press Q to close.")

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        cv2.imshow("Jarvis Camera", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    open_camera()