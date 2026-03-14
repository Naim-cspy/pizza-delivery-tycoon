"""Pizza Delivery Tycoon - Flask Backend"""

from flask import Flask, request, jsonify, send_from_directory
from pathlib import Path
import json

from simulator import Order, Vehicle, Delivery, Hire, Hires, Orders

app = Flask(__name__, static_folder='static', static_url_path='')

# Global game state
employees = Hires()
fleet = []
orders_manager = Orders()
game_stats = {
    "money": 1000.0,
    "employees_hired": 0,
    "orders_completed": 0
}


# ===== STATIC FILES =====
@app.route("/")
def index():
    """Serve the main HTML page."""
    return send_from_directory('static', 'index.html')


@app.route("/<path:path>")
def static_files(path):
    """Serve static files (CSS, JS, etc.)."""
    return send_from_directory('static', path)


# ===== PIZZA MENU =====
@app.route("/api/menu", methods=["GET"])
def get_menu():
    """Get available pizzas, sizes, and sauces."""
    return jsonify({
        "pizzas": Order.get_available_pizzas(),
        "sizes": Order.get_available_sizes(),
        "sauces": Order.get_available_sauces()
    })


# ===== ORDERS =====
@app.route("/api/order", methods=["POST"])
def create_order():
    """Create a new pizza order."""
    try:
        data = request.json
        order = orders_manager.create_order(
            data["type"],
            int(data["quantity"]),
            data["size"],
            data["sauces"]
        )
        return jsonify({
            "success": True,
            "message": "Order created successfully!",
            "order": order
        })
    except ValueError as e:
        return jsonify({"success": False, "error": str(e)}), 400
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/orders", methods=["GET"])
def get_orders():
    """Get all orders."""
    return jsonify({
        "success": True,
        "orders": orders_manager.get_all_orders(),
        "total_orders": orders_manager.count_orders(),
        "total_revenue": orders_manager.get_total_revenue()
    })


@app.route("/api/order/<int:order_id>", methods=["GET"])
def get_order(order_id):
    """Get a specific order."""
    order = orders_manager.get_order(order_id)
    if order:
        return jsonify({"success": True, "order": order})
    return jsonify({"success": False, "error": "Order not found"}), 404


@app.route("/api/order/<int:order_id>/status", methods=["PUT"])
def update_order_status(order_id):
    """Update order status (pending, delivering, completed)."""
    try:
        data = request.json
        status = data.get("status")
        
        if status not in ["pending", "delivering", "completed"]:
            return jsonify({
                "success": False,
                "error": "Invalid status. Must be: pending, delivering, or completed"
            }), 400
        
        order = orders_manager.update_status(order_id, status)
        if order:
            if status == "completed":
                game_stats["money"] += order["total"]
                game_stats["orders_completed"] += 1
            return jsonify({"success": True, "order": order})
        return jsonify({"success": False, "error": "Order not found"}), 404
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


# ===== VEHICLES/FLEET =====
@app.route("/api/vehicles", methods=["GET"])
def get_available_vehicles():
    """Get available vehicle types for purchase."""
    return jsonify({
        "success": True,
        "available": {
            "Bicycle": {"speed": 10, "cost": 100},
            "Motorcycle": {"speed": 120, "cost": 5000},
            "Van": {"speed": 150, "cost": 20000}
        }
    })


@app.route("/api/fleet", methods=["GET"])
def get_fleet():
    """Get current fleet of vehicles."""
    return jsonify({
        "success": True,
        "fleet": Vehicle.get_fleet(),
        "count": len(Vehicle.get_fleet())
    })


@app.route("/api/fleet/purchase", methods=["POST"])
def purchase_vehicle():
    """Purchase a vehicle for the fleet."""
    try:
        data = request.json
        vehicle_type = data.get("type")
        
        # Vehicle costs
        costs = {"Bicycle": 100, "Motorcycle": 5000, "Van": 20000}
        
        if vehicle_type not in costs:
            return jsonify({"success": False, "error": "Invalid vehicle type"}), 400
        
        cost = costs[vehicle_type]
        if game_stats["money"] < cost:
            return jsonify({
                "success": False,
                "error": f"Not enough money! Need ${cost}, have ${game_stats['money']:.2f}"
            }), 400
        
        vehicle = Vehicle(vehicle_type)
        result = vehicle.add()
        
        game_stats["money"] -= cost
        
        return jsonify({
            "success": True,
            "message": result,
            "money": game_stats["money"],
            "fleet": Vehicle.get_fleet()
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


# ===== EMPLOYEES =====
@app.route("/api/employees/available", methods=["GET"])
def get_available_employees():
    """Get available employees for hire."""
    return jsonify({
        "success": True,
        "available": {
            "John": {"salary": 20},
            "Max": {"salary": 18},
            "Adam": {"salary": 23},
            "Nick": {"salary": 15}
        }
    })


@app.route("/api/employees", methods=["GET"])
def get_employees():
    """Get current team of employees."""
    return jsonify({
        "success": True,
        "employees": employees.get_all(),
        "count": employees.get_count(),
        "total_salary_per_hour": employees.get_total_salary()
    })


@app.route("/api/hire/<name>", methods=["POST"])
def hire_employee(name):
    """Hire an employee."""
    try:
        hire = Hire(name)
        result = employees.add(hire)
        
        return jsonify({
            "success": True,
            "message": result,
            "employees": employees.get_all(),
            "total_salary_per_hour": employees.get_total_salary()
        })
    except ValueError as e:
        return jsonify({"success": False, "error": str(e)}), 400
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/fire/<name>", methods=["POST"])
def fire_employee(name):
    """Fire an employee."""
    try:
        result = employees.remove(name)
        return jsonify({
            "success": True,
            "message": result,
            "employees": employees.get_all(),
            "total_salary_per_hour": employees.get_total_salary()
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


# ===== GAME STATE =====
@app.route("/api/game/stats", methods=["GET"])
def get_game_stats():
    """Get current game statistics."""
    return jsonify({
        "success": True,
        "stats": game_stats,
        "employees_count": employees.get_count(),
        "fleet_count": len(Vehicle.get_fleet()),
        "pending_orders": sum(1 for o in orders_manager.get_all_orders() if o["status"] == "pending")
    })


@app.route("/api/game/reset", methods=["POST"])
def reset_game():
    """Reset the game to initial state."""
    global employees, fleet, orders_manager, game_stats
    
    employees = Hires()
    fleet = []
    orders_manager = Orders()
    Vehicle.reset_fleet()
    game_stats = {
        "money": 1000.0,
        "employees_hired": 0,
        "orders_completed": 0
    }
    
    return jsonify({
        "success": True,
        "message": "Game reset successfully!"
    })


# ===== ERROR HANDLERS =====
@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({"success": False, "error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({"success": False, "error": "Internal server error"}), 500


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
