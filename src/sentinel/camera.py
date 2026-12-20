"""
Camera related functionality
separate from the main application.
"""

import cv2
import time
from datetime import datetime

class Camera():
    def __init__(self, camera_id, name, url):
        self.camera_id = camera_id
        self.name = name
        self.url = url

        self.capture = None
        self.online = False

        self.last_frame_time = None
        self.last_checked = None
        self.reconnect_interval = 5
        self.next_reconnect = 0

        self.total_frames = 0

    def connect(self):
        print(f"Connecting to {self.name}...")
        self.capture = cv2.VideoCapture(self.url)

        if self.capture.isOpened():
            self.online = True
            print(f"{self.name} connected!")
            return True

        self.online = False
        self.capture.release()
        self.capture = None
        print(f"Could not connect to {self.name}.")
        return False

    def disconnect(self):
        if self.capture is not None:
            self.capture.release()
            self.capture = None

        self.online = False

    def read_frame(self):
        self.last_checked = datetime.now()
        if self.capture is None:
            if time.monotonic() >= self.next_reconnect:
                self.next_reconnect = (time.monotonic() + self.reconnect_interval)
                self.connect()
            return None
        success, frame = self.capture.read()

        if success:
            self.last_frame_time = datetime.now()
            self.total_frames += 1
            self.online = True

            return frame
        self.disconnect()
        self.next_reconnect = (time.monotonic() + self.reconnect_interval)

        print(f"{self.name} lost connection!")

        return None

    def get_status(self):
        if self.online:
            return "ONLINE"
        return "OFFLINE"