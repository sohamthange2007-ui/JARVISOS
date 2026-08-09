from mediapipe.tasks.python import vision
print('vision module file:', vision.__file__)
print('has hand_landmarker:', hasattr(vision, 'HandLandmarker'))
print('has gesture_recognizer:', hasattr(vision, 'GestureRecognizer'))
print('dir vision contains:', [a for a in dir(vision) if 'Hand' in a or 'Gesture' in a])
