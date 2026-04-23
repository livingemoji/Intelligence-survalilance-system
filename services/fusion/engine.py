import time

class FusionEngine:
    def __init__(self, grace_period=4.0):
        self.grace_period = grace_period 
        self.last_wifi_time = 0
        self.last_vision_time = 0

    def evaluate_environment(self, active_persons, wifi_data):
        current_time = time.time()
        camera_sees_people = len(active_persons) > 0
        
        if wifi_data["status"] == "JAMMED":
            return "CRITICAL: RF JAMMING DETECTED!", (0, 0, 255), "jammer_warning" 
            
        wifi_detects_device = wifi_data["status"] == "OK"
        
        # --- NEW LOGIC: Connected vs Probing ---
        is_connected = wifi_detects_device and wifi_data.get("network_status") == "CONNECTED"
        is_probing = wifi_detects_device and wifi_data.get("network_status") == "PROBING"
        device_name = wifi_data.get('device_name', 'Unknown') if wifi_detects_device else "None"

        if camera_sees_people:
            self.last_vision_time = current_time
        if wifi_detects_device:
            self.last_wifi_time = current_time

        # 1. GREEN: Device is fully authenticated to our network
        if is_connected:
            return f"SYSTEM CLEAR: {device_name} (Authenticated)", (0, 255, 0), "clear"

        # 2. ORANGE: Camera sees a person, and an unauthenticated device is probing us!
        if camera_sees_people and is_probing:
            return f"SUSPICIOUS: Unknown Person & Probing Device", (0, 165, 255), "probing_warning" 
            
        # 3. YELLOW: Camera sees someone, but NO device at all (Dummy/Spoof grace period)
        elif camera_sees_people and not wifi_detects_device:
            if (current_time - self.last_wifi_time) > self.grace_period:
                return "THREAT MEDIUM: Person has no device. (Spoof?)", (0, 165, 255), "spoof_warning"
            else:
                return "THREAT LOW: Vision Active (Awaiting Wi-Fi)", (255, 255, 0), "pending"
                
        # 4. RED: Hidden device probing near the camera, but camera sees nothing
        elif not camera_sees_people and is_probing:
            if (current_time - self.last_vision_time) > self.grace_period:
                return f"THREAT HIGH: Hidden Probing Device ({wifi_data['signal_strength']}dBm)", (0, 0, 255), "hidden_warning"
            else:
                return "THREAT LOW: Wi-Fi Active (Awaiting Vision)", (255, 255, 0), "pending"
                
        else:
            return "SYSTEM CLEAR: No Targets", (255, 255, 255), "clear"