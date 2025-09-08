from face_detector import FaceDetector
from camera_manager import CameraManager
from api_client import APIClient
import cv2
class FaceDetectionSystem:
    def __init__(
                 self, model_path='best.pt',
                 detection_threshold=0.5,
                 api_url="http://192.168.1.13:8000/blog/control/"
                 ):
        
        self.face_detector = FaceDetector(model_path, detection_threshold)
        self.camera_manager = CameraManager()
        self.api_client = APIClient(api_url)

    def process_detection(self, frame):
        if self.face_detector.detect_face_presence(frame):
            is_recognized, name = self.face_detector.identify_face(frame)
            
            self.api_client.send_face_data(name)
            
            return name
        return "no_face"

    def run(self):
        if not self.camera_manager.open_camera():
            print("failed to open camera")
            return

        try:
            while True:
                ret, frame = self.camera_manager.read_frame()
                if not ret:
                    continue

                self.process_detection(frame)

                self.camera_manager.display_frame('Face Detection', frame)

                if self.camera_manager.check_exit_key():
                    break

        finally:
            self.camera_manager.release_camera()
            cv2.destroyAllWindows()

if __name__ == "__main__":
    detection_system = FaceDetectionSystem()
    detection_system.run()