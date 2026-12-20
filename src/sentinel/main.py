"""
The main file of the Sentinel project.
"""

import cv2
import time
from ultralytics import YOLO
from camera import Camera
import logging
import numpy as np

TARGET_CLASSES = [0, 2, 5, 7]
CAMERA_URL = str(input("insert camera url: "))

def main():
    """
    include the wanted recognition model
    """
    model = YOLO("yolo26n.pt")
    cap = cv2.VideoCapture(CAMERA_URL)

    camera = Camera(
            camera_id=1,
            name="Android Camera",
            url=CAMERA_URL
        )

    camera.connect()

    print("\nSENTINEL CAMERA MONITOR")
    print("-" * 40)

    previous_status = None

    logging.getLogger("ultralytics").setLevel(logging.ERROR)
    last_log = 0.0

    while True:

        frame = camera.read_frame()

        status = camera.get_status()
        """
        Reconnecting function
        """
        while camera.get_status() == "offline":
            camera.connect()
            if time.monotonic() - last_log > 10:
                print(f"\nStatus: OFFLINE | Frames: {frame}", "\n", flush=True)
                last_log = time.monotonic()
            time.sleep(1)

        if status != previous_status:
            print(f"\nCamera status changed: {status}")
            previous_status = status

        """
        Here's the recognizing part
        """
        results = model.predict(
            frame,
            classes=TARGET_CLASSES,
            conf=0.4,
            imgsz=640,
            verbose=False,
        )
        annotated = results[0].plot()

        if frame is not None:

            cv2.imshow(
                "Sentinel - Camera Monitoring",
                annotated
            )

        """
        The alerting system
        """
        h, w = annotated.shape[:2]
        zone = np.array([[int(w * 0.75), 0], [w, 0], [w, h], [int(w * 0.75), h]], np.int32)
        hits = [
            int(c) for (x1, _, x2, y2), c in
            zip(results[0].boxes.xyxy.cpu().numpy(),
                results[0].boxes.cls.cpu().numpy())
            if int(c) in {0, 2, 5, 7} and cv2.pointPolygonTest(zone,
                                                               ((x1 + x2) / 2,
                                                                float(y2)),
                                                               False) >= 0
        ]
        cv2.polylines(annotated, [zone], True,
                      (0, 0, 255) if hits else (0, 255, 255), 2)
        if hits and time.monotonic() - last_alert > 5:
            last_alert = time.monotonic()
            print(" ALERT:", hits, flush=True)


        if camera.last_frame_time is not None:
            last_frame = camera.last_frame_time.strftime(
                "%H:%M:%S"
            )
        else:
            last_frame = "Never"

        print(
            f"\rStatus: {status} | "
            f"Frames received: {camera.total_frames} | "
            f"Last frame: {last_frame}",
            end="",
            flush=True
        )

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    camera.disconnect()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
