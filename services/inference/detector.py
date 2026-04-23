import cv2
from ultralytics import YOLO
from core.config.settings import settings

class ObjectDetector:
    def __init__(self):
        print(f"Loading YOLO model: {settings.YOLO_MODEL}...")
        self.model = YOLO(settings.YOLO_MODEL)
        self.animal_classes = [14, 15, 16, 17, 18, 19, 20, 21, 22, 23] 

    def process_frame(self, frame):
        # Run tracking using the new Pose model!
        results = self.model.track(
            frame, 
            persist=True, 
            tracker="bytetrack.yaml", 
            conf=0.5, 
            verbose=False
        )
        
        # We let YOLO automatically draw the complex skeleton lines for us!
        annotated_frame = results[0].plot()
        
        active_persons = {}
        
        if results[0].boxes is not None and results[0].boxes.id is not None:
            boxes = results[0].boxes.xyxy.cpu().numpy()
            track_ids = results[0].boxes.id.int().cpu().tolist()
            class_ids = results[0].boxes.cls.int().cpu().tolist()
            
            # We also extract the keypoints (the skeleton joints) for future dummy logic
            if results[0].keypoints is not None:
                keypoints = results[0].keypoints.xy.cpu().numpy()
            else:
                keypoints = [None] * len(boxes)

            frame_height, frame_width = frame.shape[:2]
            total_frame_area = frame_height * frame_width

            for box, track_id, class_id, kpts in zip(boxes, track_ids, class_ids, keypoints):
                x1, y1, x2, y2 = map(int, box)
                
                box_area = (x2 - x1) * (y2 - y1)
                area_percentage = (box_area / total_frame_area) * 100
                
                if area_percentage < 3.0:
                    continue 

                if class_id == 0:
                    cx = int((x1 + x2) / 2)
                    cy = int((y1 + y2) / 2)
                    active_persons[track_id] = (cx, cy)
                    
                    # We can still draw our custom text over YOLO's skeleton
                    cv2.putText(annotated_frame, f"Person ID:{track_id}", (x1, y1 - 10), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    
        return annotated_frame, active_persons