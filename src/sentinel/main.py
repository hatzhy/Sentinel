"""
The main file of the Sentinel project.
"""

from datetime import datetime

class Camera:
    def __init__(self, camera_id, name, online):
        self.camera_id = camera_id
        self.name = name
        self.online = online
        self.last_checked = None


    def check_status(self):
        self.last_checked = datetime.now()
        if self.online:
            return "ONLINE"
        else:
            return "OFFLINE"

def main():
    cameras = [
        Camera(1, "Main Entrance", False),
        Camera(2, "Warehouse", True),
        Camera(3, "Parking Lot", False),
        Camera(4, "Back Entrance", True)
        Camera(5, "Parking Lot", True),
        Camera(6, "Back Entrance", True)
    ]

    print("SENTINEL CAMERA MONITOR")
    print("-" * 35)

    for camera in cameras:
        status = camera.check_status()

        print(
            f"Camera {camera.camera_id}: "
            f"{camera.name} - {status}"
        )

    print("-" * 35)


if __name__ == "__main__":
    main()