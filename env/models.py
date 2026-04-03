from pydantic import BaseModel

class MaintenanceAction(BaseModel):
    action: str  # e.g. "shutdown", "maintenance", "do_nothing"


class MaintenanceObservation(BaseModel):
    temperature: float
    vibration: float
    pressure: float
    health: str  
