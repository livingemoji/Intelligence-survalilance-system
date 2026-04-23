import cv2
import time 
import numpy as np 
from services.ingestion.camera_reader import CameraReader
from services.inference.detector import ObjectDetector
from services.events.behavior_analyzer import BehaviorAnalyzer
from services.wifi_scanner.scanner import WifiScanner      
from services.fusion.engine import FusionEngine            
from core.schemas.event import SurveillanceEvent   
from core.logging.logger import log_event          

def main():
    print("Starting the Intelligent Surveillance Pipeline...")
    
    camera = CameraReader()
    detector = ObjectDetector() 
    behavior_analyzer = BehaviorAnalyzer(loiter_threshold=5.0) 
    wifi_scanner = WifiScanner()                           
    fusion_engine = FusionEngine(grace_period=4.0)                        
    
    last_loiter_time = 0 
    last_intrusion_time = 0 
    last_fusion_event_time = 0 
    
    try:
        for raw_frame in camera.stream_frames():
            
            # 1. Sensor Data
            processed_frame, active_persons = detector.process_frame(raw_frame)
            wifi_data = wifi_scanner.scan_network()        
            
            # Draw the Restricted Zone
            cv2.polylines(processed_frame, [behavior_analyzer.restricted_zone], 
                          isClosed=True, color=(0, 255, 255), thickness=2)
            
            # 2. Behavior & Fusion Analysis
            current_ids = list(active_persons.keys())
            loiterers = behavior_analyzer.check_loitering(current_ids)
            intruders = behavior_analyzer.check_intrusion(active_persons)
            
            fusion_text, fusion_color, fusion_state = fusion_engine.evaluate_environment(active_persons, wifi_data)
            
            # 3. Secondary Dashboard Window
            # 3. Secondary Dashboard Window
            dashboard = np.zeros((250, 600, 3), dtype=np.uint8)
            cv2.putText(dashboard, "--- SENSOR TELEMETRY ---", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            if wifi_data["status"] == "JAMMED":
                cv2.putText(dashboard, "Wi-Fi: JAMMING SIGNAL INTERFERENCE!", (10, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
            elif wifi_data["status"] == "OK":
                # --- Show Connected vs Probing on screen! ---
                conn_status = wifi_data.get("network_status", "UNKNOWN")
                wifi_text = f"Wi-Fi: {wifi_data['device_name']} [{conn_status}] ({wifi_data.get('signal_strength', '')}dBm)"
                
                # Text is Green if connected, Orange if probing
                color = (0, 255, 0) if conn_status == "CONNECTED" else (0, 165, 255)
                cv2.putText(dashboard, wifi_text, (10, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 1)
            else:
                cv2.putText(dashboard, "Wi-Fi Scanner: NO DEVICES", (10, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (100, 100, 100), 1)
            
            cv2.putText(dashboard, "--- FUSION ENGINE ---", (10, 140), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(dashboard, fusion_text, (10, 190), cv2.FONT_HERSHEY_SIMPLEX, 0.6, fusion_color, 2)

            # 4. Event Generation
            current_time = time.time()
            if loiterers and (current_time - last_loiter_time > 5.0): 
                event = SurveillanceEvent(event_type="loitering", source="vision", confidence=0.95, timestamp=current_time, track_ids=loiterers)
                log_event(event.model_dump_json())
                last_loiter_time = current_time 

            if intruders and (current_time - last_intrusion_time > 3.0): 
                event = SurveillanceEvent(event_type="intrusion", source="vision", confidence=0.99, timestamp=current_time, track_ids=intruders)
                log_event(event.model_dump_json())
                last_intrusion_time = current_time 
                cv2.rectangle(processed_frame, (0, 0), (640, 50), (0, 165, 255), -1) 
                cv2.putText(processed_frame, f"INTRUSION ID: {intruders}", (20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
            
            # Fusion Security Events
            if fusion_state in ["spoof_warning", "hidden_warning", "jammer_warning"] and (current_time - last_fusion_event_time > 5.0):
                event = SurveillanceEvent(
                    event_type="fusion_anomaly", 
                    source="fusion_engine", 
                    confidence=0.85, 
                    timestamp=current_time, 
                    track_ids=current_ids,
                    details=f"Anomaly triggered: {fusion_state}"
                )
                log_event(event.model_dump_json())
                last_fusion_event_time = current_time

            # 5. Display Windows
            cv2.imshow("Surveillance Feed", processed_frame)
            cv2.imshow("Telemetry Dashboard", dashboard)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
                
    except KeyboardInterrupt:
        print("\nPipeline stopped.")
    finally:
        camera.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()