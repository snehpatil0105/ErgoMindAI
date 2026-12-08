import cv2


class WebcamDetector:

    def __init__(self, camera_index=0):
        self.camera_index = camera_index
        self.cap = None

    def start_camera(self):
        self.cap = cv2.VideoCapture(self.camera_index)

        if not self.cap.isOpened():
            raise Exception("Unable to access webcam")

    def get_frame(self):
        if self.cap is None:
            return None

        ret, frame = self.cap.read()

        if not ret:
            return None

        return frame

    def release_camera(self):
        if self.cap:
            self.cap.release()

        cv2.destroyAllWindows()