import cv2
import time
from core.config.settings import settings

class CameraReader:
    def __init__(self):
        self.source = settings.CAMERA_SOURCE
        self.cap = cv2.VideoCapture(self.source)
        
        if not self.cap.isOpened():
            raise ValueError(f"Error: Could not open video source {self.source}")

    def stream_frames(self):
        """
        A generator that yields frames from the camera.
        Using 'yield' instead of 'return' turns this into a pipeline producer.
        """
        while True:
            ret, frame = self.cap.read()
            
            if not ret:
                print("Failed to grab frame. Exiting stream.")
                break
                
            # Yield the frame to whatever service is calling this function
            yield frame
            
            # A tiny sleep to simulate our TARGET_FPS and not overload the CPU
            time.sleep(1.0 / settings.TARGET_FPS)

    def release(self):
        """Clean up the camera resource when done."""
        self.cap.release()