import cv2
from ultralytics import YOLO
from camera import Camera

STREAM_URL = str(input("insert stream url: "))
TARGET_CLASSES = [0, 2, 5, 7]
camera = Camera(1, "Android camera", STREAM_URL)
def main():
    model = YOLO("yolo26n.pt")
    cap = cv2.VideoCapture(STREAM_URL)

    if not cap.isOpened():
        raise RuntimeError(f"Could not open IP Webcam stream: {STREAM_URL}")

    while True:
        ret, frame = cap.read()
        if not ret:
            continue  # Brief network hiccup; break instead if you prefer exiting

        results = model.predict(
            frame,
            classes=TARGET_CLASSES,
            conf=0.4,
            imgsz=640,
            verbose=False,
        )
        annotated = results[0].plot()

        cv2.imshow("IP Webcam Local Detection (q to quit)", annotated)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()