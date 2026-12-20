import cv2

def main():
    CAMERA_URL = str(input("insert camera url"))
    camera = cv2.VideoCapture(CAMERA_URL)

    if not camera.isOpened():
        print("Could not connect to Android camera.")
        exit()

    print("Connected to Android camera!")

    while True:
        success, frame = camera.read()

        if not success:
            print("Lost camera connection.")
            break

        cv2.imshow("Sentinel - Android Camera", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()