import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

class Config:
    # Get the camera source, default to 0 if not found
    CAMERA_SOURCE = int(os.getenv("CAMERA_SOURCE", 0))
    
    # Target frames per second to process
    TARGET_FPS = int(os.getenv("TARGET_FPS", 15))
    
    # YOLO model path/name
    YOLO_MODEL = os.getenv("YOLO_MODEL", "yolov8n-pose.pt")

settings = Config()