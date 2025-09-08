import cv2
import mediapipe as mp # type: ignore
from ultralytics import YOLO

class FaceDetector:
    def __init__(self, model_path='best.pt', detection_threshold=0.5):
        self.model = YOLO(model_path)
        self.detection_threshold = detection_threshold
        
        # MediaPipe Face Detection
        self.mp_face_detection = mp.solutions.face_detection
        self.face_detection = self.mp_face_detection.FaceDetection(
            min_detection_confidence=detection_threshold
        )

    def detect_face_presence(self, image):
        """detect if any face is present using MediaPipe"""
        result = self.face_detection.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
        return result.detections is not None and len(result.detections) > 0

    def identify_face(self, image):
        """detect and identify face using YOLO model"""
        results = self.model(image)[0]
        
        for box in results.boxes:
            class_id = int(box.cls[0])
            confidence = box.conf[0].item()
            name = self.model.names[class_id]
            
            if name in ["mohamed", "Mohamed"] and confidence >= self.detection_threshold:
                return True, name
        
        return False, "unknown"