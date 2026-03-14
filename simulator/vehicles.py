"""Vehicle management for pizza delivery fleet."""

VEHICLE_SPECS = {
    "Bicycle": 10,      # speed in km/h
    "Motorcycle": 120,
    "Van": 150
}


class Vehicle:
    """Represents a delivery vehicle."""
    
    owned_vehicles = []  # Class variable to track purchased vehicles
    
    def __init__(self, type: str):
        """Initialize a vehicle of the given type."""
        if type not in VEHICLE_SPECS:
            raise ValueError(f"Unavailable vehicle: {type}")
        self.type = type
        self.speed = VEHICLE_SPECS[type]
    
    def add(self) -> str:
        """Add this vehicle to the fleet."""
        if self.type not in Vehicle.owned_vehicles:
            Vehicle.owned_vehicles.append(self.type)
            return f"{self.type} added to fleet!"
        return f"{self.type} already in fleet!"
    
    def to_dict(self):
        """Return vehicle information as dictionary."""
        return {
            "type": self.type,
            "speed": self.speed
        }
    
    @classmethod
    def get_fleet(cls) -> list:
        """Get all vehicles in fleet."""
        return cls.owned_vehicles
    
    @classmethod
    def reset_fleet(cls):
        """Reset the fleet (for testing)."""
        cls.owned_vehicles = []
