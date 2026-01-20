import cv2

# Initialize HOG descriptor with pre-trained people detector
hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

def detect_humans(frame):
    # Resize frame for better detection
    frame_resized = cv2.resize(frame, (640, 480))

    # Detect people
    boxes, weights = hog.detectMultiScale(
        frame_resized,
        winStride=(8, 8),
        padding=(16, 16),
        scale=1.05
    )

    humans = []
    for (x, y, w, h) in boxes:
        humans.append((x, y, w, h))

    return humans
