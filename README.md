# Pizza Delivery Tycoon

A complete browser-based pizza delivery business simulator built with Flask and vanilla JavaScript.

## Features

- **Order Management**: Create, track, and complete pizza orders
- **Fleet Management**: Purchase and manage delivery vehicles (Bicycle, Motorcycle, Van)
- **Team Management**: Hire employees to scale your business
- **Business Statistics**: Track revenue, orders, and business performance
- **Real-time Updates**: Live game state updates every 2 seconds
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Clean Code**: Well-structured Python backend with comprehensive documentation

## Project Structure

```
pizza_simulator/
├── app.py                 # Flask backend server
├── requirements.txt       # Python dependencies
├── data/
│   └── pizza_inventory.json   # Menu and pricing data
├── simulator/
│   ├── __init__.py        # Module exports
│   ├── order.py          # Order class and logic
│   ├── orders.py         # Orders manager
│   ├── delivery.py       # Delivery management
│   ├── vehicles.py       # Vehicle classes
│   ├── hire.py           # Hire redirects to hires
│   └── hires.py          # Employee management
├── Systems/
│   ├── __init__.py
│   ├── adversity.py      # (For future expansion)
│   └── clients.py        # (For future expansion)
└── static/
    ├── index.html        # Main game interface
    ├── style.css         # Styling and layouts
    └── script.js         # Frontend logic and API calls
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Navigate to project directory**:
   ```bash
   cd pizza_simulator
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   # Activate it:
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Game

1. **Start the Flask server**:
   ```bash
   python app.py
   ```

2. **Open in browser**:
   - Navigate to `http://localhost:5000`
   - The game will load automatically

## How to Play

### Orders (📦)
- Select pizza type, quantity, size, and sauce
- Click "Place Order" to create an order
- Mark orders as "Delivering" or "Completed" to earn money
- Complete orders to add revenue to your account

### Fleet (🚗)
- Purchase vehicles to expand delivery capacity
- Each vehicle has different speeds and costs
- Vehicles help you complete deliveries faster
- Available vehicles: Bicycle ($100), Motorcycle ($5,000), Van ($20,000)

### Team (👥)
- Hire employees to grow your business
- Each employee has a salary cost per hour
- More staff allows you to handle more orders
- Available employees: John ($20/hr), Max ($18/hr), Adam ($23/hr), Nick ($15/hr)

### Stats (📊)
- Track your total money and business metrics
- Monitor completed orders and revenue
- View pending orders count
- Check your fleet and team size

### Settings (⚙️)
- Reset game to start over
- View game information and tips

## Game Mechanics

- **Starting Money**: $1,000
- **Order Revenue**: Based on pizza type, size, and sauce
- **Vehicle Cost**: One-time purchase
- **Employee Cost**: Per-hour salary (accumulated)
- **Objective**: Build a profitable pizza delivery business!

## API Endpoints

### Orders
- `GET /api/menu` - Get available pizzas, sizes, and sauces
- `POST /api/order` - Create a new order
- `GET /api/orders` - Get all orders
- `GET /api/order/<id>` - Get specific order
- `PUT /api/order/<id>/status` - Update order status

### Fleet
- `GET /api/vehicles` - Get available vehicles
- `GET /api/fleet` - Get current fleet
- `POST /api/fleet/purchase` - Purchase a vehicle

### Team
- `GET /api/employees/available` - Get available employees
- `GET /api/employees` - Get hired employees
- `POST /api/hire/<name>` - Hire an employee
- `POST /api/fire/<name>` - Fire an employee

### Game
- `GET /api/game/stats` - Get game statistics
- `POST /api/game/reset` - Reset game

## Customization

### Change Pizza Menu
Edit `data/pizza_inventory.json` to add new pizzas, sauces, or sizes.

### Adjust Vehicle Costs
Modify the `costs` dictionary in `app.py` at the `purchase_vehicle()` endpoint.

### Change Starting Money
Update `game_stats["money"]` in `app.py` initialization.

### Modify Employee Salaries
Edit `AVAILABLE_EMPLOYEES` in `simulator/hires.py`.

## Code Quality

- **Well-documented**: All functions have docstrings
- **Type hints**: Parameters are type-annotated
- **Clean code**: Follows PEP 8 standards
- **Error handling**: Comprehensive exception handling
- **API design**: RESTful API structure
- **Frontend**: Modern vanilla JavaScript with async/await
- **Styling**: Professional CSS with responsive design

## Troubleshooting

### Flask won't start
```bash
# Make sure Flask is installed
pip install flask

# Check Python version (needs 3.8+)
python --version
```

### Port 5000 already in use
```bash
# Change the port in app.py:
app.run(debug=True, host="127.0.0.1", port=5001)

# Then access at http://localhost:5001
```

### CSS/JS not loading
- Make sure the `static/` folder exists in the same directory as `app.py`
- Check browser console (F12) for errors
- Clear browser cache and reload

## Future Enhancements

Potential features for expansion:
- Customer satisfaction ratings
- Weather impact on deliveries
- Advanced scheduling system
- Multiplayer business competition
- Save/load game states
- Achievement system
- More delivery vehicle types
- Special promotions and events

## License

This project is free to use and modify for educational purposes.

## Support

For issues or questions, check the code comments and docstrings for detailed explanations.
