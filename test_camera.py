import cv2
from camera_vision import CameraManager

camera = CameraManager()

while True:
    frame = camera.get_frame()

    if frame is None:
        break

    cv2.imshow("Camera Manager Test", frame)

    if cv2.waitKey(1) == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()