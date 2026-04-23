import time
import cv2
import numpy as np

class BehaviorAnalyzer:
    def __init__(self, loiter_threshold=5.0):
        self.loiter_threshold = loiter_threshold 
        self.track_history = {} 
        
        # Define a Restricted Zone (A polygon shape using X, Y coordinates)
        # For a standard 640x480 webcam, this creates a box on the right side of the screen.
        self.restricted_zone = np.array([[400, 100], [600, 100], [600, 400], [400, 400]], np.int32)

    def check_loitering(self, current_ids):
        # (Leave your existing check_loitering code exactly as it is)
        current_time = time.time()
        loitering_alerts = []

        active_ids = set(current_ids)
        for tracked_id in list(self.track_history.keys()):
            if tracked_id not in active_ids:
                del self.track_history[tracked_id]

        for track_id in current_ids:
            if track_id not in self.track_history:
                self.track_history[track_id] = current_time 
            else:
                time_spent = current_time - self.track_history[track_id]
                if time_spent > self.loiter_threshold:
                    loitering_alerts.append(track_id)

        return loitering_alerts

    def check_intrusion(self, active_persons):
        """
        Takes the dictionary of {id: (cx, cy)} and checks if the center point 
        is inside the restricted polygon.
        """
        intruders = []
        
        for track_id, center_point in active_persons.items():
            # pointPolygonTest returns > 0 if inside, 0 if on the line, < 0 if outside
            result = cv2.pointPolygonTest(self.restricted_zone, center_point, False)
            
            if result >= 0:
                intruders.append(track_id)
                
        return intruders