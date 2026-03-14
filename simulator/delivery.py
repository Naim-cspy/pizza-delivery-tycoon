"""Delivery management for pizza orders."""

from .vehicles import Vehicle


class Delivery:
    """Manages pizza deliveries using vehicles."""
    
    FREE_THRESHOLD = 30  # minutes - free pizza if delivery takes longer
    
    def __init__(self, vehicle: Vehicle, distance: float, order_id: int = None):
        """
        Initialize a delivery.
        
        Args:
            vehicle: Vehicle instance for delivery
            distance: Distance in kilometers
            order_id: Optional order ID being delivered
        """
        if vehicle.type not in Vehicle.owned_vehicles:
            raise ValueError("Vehicle must be owned before delivery.")
        self.vehicle = vehicle
        self.distance = distance
        self.order_id = order_id
        self.status = "pending"
    
    def is_free(self, estimated_time: float) -> bool:
        """Check if pizza should be free based on delivery time."""
        return estimated_time > self.FREE_THRESHOLD
    
    def get_price_status(self, price: float, estimated_time: float) -> dict:
        """Get delivery status with pricing."""
        is_free = self.is_free(estimated_time)
        return {
            "free": is_free,
            "price": 0.0 if is_free else price,
            "message": "Pizza is free!" if is_free else f"Pizza price: ${price:.2f}"
        }
    
    def estimated_arrival(self) -> dict:
        """Calculate estimated arrival time."""
        if self.vehicle.speed == 0:
            return {
                "minutes": None,
                "message": "This vehicle cannot move!"
            }
        minutes = round(self.distance / self.vehicle.speed * 60, 1)
        return {
            "minutes": minutes,
            "message": f"Estimated arrival in ~{int(minutes)} minutes"
        }
    
    def to_dict(self):
        """Return delivery information as dictionary."""
        arrival = self.estimated_arrival()
        return {
            "order_id": self.order_id,
            "vehicle": self.vehicle.type,
            "distance": self.distance,
            "status": self.status,
            "estimated_minutes": arrival["minutes"]
        }
