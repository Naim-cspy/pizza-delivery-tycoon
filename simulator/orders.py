"""Order management for pizza delivery business."""

from .order import Order


class Orders:
    """Manages multiple pizza orders."""
    
    def __init__(self):
        self.orders = []
        self.order_id_counter = 1
    
    def create_order(self, type: str, quantity: int, size: str, sauces: str) -> dict:
        """Create a new pizza order."""
        order = Order(type, quantity, size, sauces)
        order_data = {
            "id": self.order_id_counter,
            "type": type,
            "quantity": quantity,
            "size": size,
            "sauces": sauces,
            "description": str(order),
            "total": order.total(),
            "status": "pending"
        }
        self.orders.append(order_data)
        self.order_id_counter += 1
        return order_data
    
    def get_all_orders(self) -> list:
        """Get all orders."""
        return self.orders
    
    def get_order(self, order_id: int) -> dict:
        """Get a specific order by ID."""
        for order in self.orders:
            if order["id"] == order_id:
                return order
        return None
    
    def update_status(self, order_id: int, status: str) -> dict:
        """Update order status (pending, delivering, completed)."""
        order = self.get_order(order_id)
        if order:
            order["status"] = status
            return order
        return None
    
    def get_total_revenue(self) -> float:
        """Calculate total revenue from all orders."""
        return sum(order["total"] for order in self.orders)
    
    def count_orders(self) -> int:
        """Get total number of orders."""
        return len(self.orders)
