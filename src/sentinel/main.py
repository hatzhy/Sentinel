"""
The main file of the Sentinel project.
"""

import cv2
import time
from camera import Camera

CAMERA_URL = str(input("insert camera url"))

def main():
    camera = Camera(
            camera_id=1,
            name="Android Camera",
            url=CAMERA_URL
        )

    camera.connect()

    print("\nSENTINEL CAMERA MONITOR")
    print("-" * 40)

    previous_status = None

    while True:

        frame = camera.read_frame()

        status = camera.get_status()

        if status != previous_status:
            print(f"\nCamera status changed: {status}")
            previous_status = status

        if frame is not None:

            cv2.imshow(
                "Sentinel - Camera Monitoring",
                frame
            )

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

    camera.disconnect()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
