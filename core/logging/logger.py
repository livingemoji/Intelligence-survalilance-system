import logging
import os

# Create a logs directory if it doesn't exist
os.makedirs("logs", exist_ok=True)

# Configure the logger to write to a file
logging.basicConfig(
    filename='logs/surveillance_events.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def log_event(event_json: str):
    """Logs the JSON event to our file and prints it to the terminal."""
    logging.info(event_json)
    print(f"\n[EVENT DISPATCHED]: {event_json}\n")