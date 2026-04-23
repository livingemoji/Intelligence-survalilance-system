from pydantic import BaseModel
from typing import Optional

class SurveillanceEvent(BaseModel):
    event_type: str        # e.g., "loitering", "intrusion"
    source: str            # e.g., "vision", "wifi", "fusion"
    confidence: float      # e.g., 0.88
    timestamp: float       # Unix timestamp
    track_ids: list[int]   # Which IDs caused the event
    details: Optional[str] = None # Extra info