"""
The main file of the Sentinel project.
"""

from datetime import datetime
import time
import socket

class Camera:
    def __init__(self, camera_id, name, address, port):
        self.camera_id = camera_id
        self.name = name
        self.address = address
        self.port = port
        self.online = False
        self.last_checked = None


    def check_status(self):
        self.last_checked = datetime.now()
        try:
            with socket.create_connection((self.address, self.port), timeout=2) as connection:
                response = connection.recv(1024)
                if response == b"SENTINEL_CAMERA_OK":
                    self.online = True
                else:
                    self.online = False
        except(OSError, TimeoutError):
            self.online = False
        return self.online


def main():
    cameras = [
        Camera(1, "Main Entrance", "127.0.0.1", 9001),
        Camera(2, "Warehouse","127.0.0.1", 9002),
        Camera(3, "Parking Lot", "127.0.0.1", 9003),
        Camera(4, "Back Entrance", "127.0.0.1", 9004)
    ]

    print("SENTINEL CAMERA MONITOR")
    print("-" * 50)

    while True:
        print(f"\nChecking cameras at {datetime.now().strftime('%H:%M:%S')}")
        for camera in cameras:
            online = camera.check_status()
            status = "ONLINE" if online else "OFFLINE"

            print(
                f"Camera {camera.camera_id}: "
                f"{camera.name:<15} | {status}"
            )

        print("-" * 50)
        time.sleep(5)


if __name__ == "__main__":
    main()