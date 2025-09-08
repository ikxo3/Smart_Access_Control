import cv2

class CameraManager:
    def __init__(self, camera_index=1): # Change to 1 for external camera
        self.camera_index = camera_index
        self.cap = None

    def open_camera(self):
        self.cap = cv2.VideoCapture(self.camera_index)
        return self.cap.isOpened()

    def read_frame(self):
        if not self.cap or not self.cap.isOpened():
            return False, None
        
        ret, frame = self.cap.read()
        if not ret:
            print("failed to grab frame")
        
        return ret, frame

    def release_camera(self):
        if self.cap:
            self.cap.release()

    def display_frame(self, window_name, frame):
        cv2.imshow(window_name, frame)

    def check_exit_key(self):
        return cv2.waitKey(5) & 0xFF == 27 #esc key to stop