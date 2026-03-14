"""Order creation and pricing for pizza orders."""

import json
from pathlib import Path

# Load pizza data once at module level
DATA_PATH = Path(__file__).parent.parent / "data/pizza_inventory.json"
with open(DATA_PATH) as f:
    PIZZA_DATA = json.load(f)


class Order:
    """Represents a pizza order."""
    
    def __init__(self, type: str, quantity: int, size: str, sauces: str) -> None:
        """
        Initialize a pizza order.
        
        Args:
            type: Pizza type (e.g., "Margherita", "Pepperoni")
            quantity: Number of pizzas
            size: Pizza size (Small, Medium, Large, etc.)
            sauces: Sauce type (Tomato Sauce, Pesto Sauce, etc.)
        
        Raises:
            ValueError: If order is invalid
        """
        if quantity == 0:
            raise ValueError("You ordered 0 pizzas!")
        
        # Validate pizza type
        pizza_names = [pizza["name"] for pizza in PIZZA_DATA["pizza"]]
        if type not in pizza_names:
            raise ValueError(f"Invalid pizza type! Available: {', '.join(pizza_names)}")
        
        # Validate size
        size_names = [size["name"] for size in PIZZA_DATA["sizes"]]
        if size not in size_names:
            raise ValueError(f"Invalid pizza size! Available: {', '.join(size_names)}")
        
        # Validate sauce
        sauce_names = [sauce["name"] for sauce in PIZZA_DATA["sauces"]]
        if sauces not in sauce_names:
            raise ValueError(f"Invalid sauce! Available: {', '.join(sauce_names)}")
        
        self.type = type
        self.quantity = quantity
        self.size = size
        self.sauces = sauces
    
    def __str__(self) -> str:
        """Return human-readable order description."""
        pizza_word = "pizza" if self.quantity == 1 else "pizzas"
        return f"You ordered {self.quantity} {self.size} {self.type} with {self.sauces} {pizza_word}."
    
    def total(self) -> float:
        """Calculate total price of the order."""
        # Get base pizza price
        pizza_price = next(
            (p["price"] for p in PIZZA_DATA["pizza"] if p["name"] == self.type),
            0
        )
        
        # Get size multiplier
        size_multiplier = next(
            (s["price_multiplier"] for s in PIZZA_DATA["sizes"] if s["name"] == self.size),
            1
        )
        
        # Get sauce price
        sauce_price = next(
            (s["price"] for s in PIZZA_DATA["sauces"] if s["name"] == self.sauces),
            0
        )
        
        # Calculate total
        return round(self.quantity * (pizza_price * size_multiplier + sauce_price), 2)
    
    def to_dict(self) -> dict:
        """Return order information as dictionary."""
        return {
            "type": self.type,
            "quantity": self.quantity,
            "size": self.size,
            "sauces": self.sauces,
            "description": str(self),
            "total": self.total()
        }
    
    @staticmethod
    def get_available_pizzas() -> list:
        """Get all available pizza types."""
        return [p["name"] for p in PIZZA_DATA["pizza"]]
    
    @staticmethod
    def get_available_sizes() -> list:
        """Get all available sizes."""
        return [s["name"] for s in PIZZA_DATA["sizes"]]
    
    @staticmethod
    def get_available_sauces() -> list:
        """Get all available sauces."""
        return [s["name"] for s in PIZZA_DATA["sauces"]]
