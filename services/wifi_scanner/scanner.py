import time
import random
import hashlib

class WifiScanner:
    def __init__(self):
        self.friendly_mac = hashlib.sha256(b"friendly_device").hexdigest()[:16]
        self.unknown_mac = hashlib.sha256(b"unknown_intruder").hexdigest()[:16]
        
        # State timers to stop the screen from flickering!
        self.current_state = "none"
        self.last_state_change = time.time()

    def scan_network(self):
        current_time = time.time()
        
        # Change the Wi-Fi scenario every 4 seconds so you can actually read it
        if current_time - self.last_state_change > 4.0:
            # 40% chance Unknown, 30% Friendly, 20% None, 10% Jammer
            self.current_state = random.choices(
                ["unknown", "friendly", "none", "jammer"], 
                weights=[0.4, 0.3, 0.2, 0.1]
            )[0]
            self.last_state_change = current_time

        if self.current_state == "jammer":
            return {"status": "JAMMED", "timestamp": current_time}

        signal_strength = random.randint(-85, -40)
        
        if self.current_state == "friendly":
            return {
                "status": "OK",
                "network_status": "CONNECTED",   # <-- AUTHENTICATED NETWORK DEVICE
                "device_id": self.friendly_mac,
                "device_name": "Alex's iPhone",
                "signal_strength": signal_strength,
                "timestamp": current_time
            }
        elif self.current_state == "unknown":
             return {
                "status": "OK",
                "network_status": "PROBING",     # <-- JUST PINGING THE AIRWAVES
                "device_id": self.unknown_mac,
                "device_name": "UNKNOWN DEVICE",
                "signal_strength": signal_strength,
                "timestamp": current_time
            }
            
        return {"status": "NO_DEVICES", "timestamp": current_time}