import cv2
from cvzone.FaceDetectionModule import FaceDetector

cap = cv2.VideoCapture(0)

detector = FaceDetector()

while True:

    success, img = cap.read()

    img, bboxs = detector.findFaces(img)

    print(bboxs)

    cv2.imshow("Face Detection", img)

    if cv2.waitKey(1) == 27:
        break