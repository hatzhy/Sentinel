"""
simulating the cameras
"""

import socketserver
import sys

class CameraHandler(socketserver.BaseRequestHandler):
    def handle(self):
        print(f"Sentinel connected to camera on port {self.server.server_address[1]}")
        self.request.sendall(b"SENTINEL_CAMERA_OK")

class CameraServer(socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True

def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 9001

    with CameraServer(("127.0.0.1", port), CameraHandler) as server:
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nCamera shutting down")

if __name__ == "__main__":
    main()