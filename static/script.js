/**
 * Pizza Delivery Tycoon - Frontend JavaScript
 * Handles all user interactions and API communication
 */

// ===== CONSTANTS =====
const API_BASE = '/api';
const REFRESH_INTERVAL = 2000; // Refresh data every 2 seconds

// ===== STATE =====
let gameState = {
    money: 0,
    orders: [],
    employees: [],
    fleet: []
};

let menu = {
    pizzas: [],
    sizes: [],
    sauces: []
};

// ===== INITIALIZATION =====
document.addEventListener('DOMContentLoaded', () => {
    initializeApp();
});

function initializeApp() {
    setupTabButtons();
    loadMenu();
    loadInitialData();
    setInterval(refreshGameState, REFRESH_INTERVAL);
}

// ===== TAB MANAGEMENT =====
function setupTabButtons() {
    const tabButtons = document.querySelectorAll('.tab-btn');
    tabButtons.forEach(btn => {
        btn.addEventListener('click', (e) => {
            const tabName = e.target.dataset.tab;
            switchTab(tabName);
        });
    });
}

function switchTab(tabName) {
    // Hide all tabs
    const tabContents = document.querySelectorAll('.tab-content');
    tabContents.forEach(tab => tab.classList.remove('active'));

    // Deactivate all buttons
    const tabButtons = document.querySelectorAll('.tab-btn');
    tabButtons.forEach(btn => btn.classList.remove('active'));

    // Activate selected tab
    document.getElementById(tabName).classList.add('active');
    event.target.classList.add('active');

    // Refresh data for special tabs
    if (tabName === 'stats') {
        updateStats();
    } else if (tabName === 'fleet') {
        loadFleet();
        loadAvailableVehicles();
    } else if (tabName === 'team') {
        loadEmployees();
        loadAvailableEmployees();
    }
}

// ===== API CALLS =====
async function apiCall(endpoint, method = 'GET', data = null) {
    try {
        const options = {
            method,
            headers: {
                'Content-Type': 'application/json'
            }
        };

        if (data) {
            options.body = JSON.stringify(data);
        }

        const response = await fetch(`${API_BASE}${endpoint}`, options);
        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || 'API Error');
        }

        return result;
    } catch (error) {
        showNotification(error.message, 'error');
        console.error('API Error:', error);
        return null;
    }
}

// ===== MENU LOADING =====
async function loadMenu() {
    const result = await apiCall('/menu');
    if (result) {
        menu = result;
        populateMenuSelects();
    }
}

function populateMenuSelects() {
    // Populate pizza types
    const pizzaSelect = document.getElementById('pizza-type');
    pizzaSelect.innerHTML = menu.pizzas.map(pizza => 
        `<option value="${pizza}">${pizza}</option>`
    ).join('');

    // Populate sizes
    const sizeSelect = document.getElementById('pizza-size');
    sizeSelect.innerHTML = menu.sizes.map(size => 
        `<option value="${size}">${size}</option>`
    ).join('');

    // Populate sauces
    const sauceSelect = document.getElementById('pizza-sauce');
    sauceSelect.innerHTML = menu.sauces.map(sauce => 
        `<option value="${sauce}">${sauce}</option>`
    ).join('');
}

// ===== ORDERS =====
async function placeOrder() {
    const pizzaType = document.getElementById('pizza-type').value;
    const quantity = document.getElementById('quantity').value;
    const size = document.getElementById('pizza-size').value;
    const sauce = document.getElementById('pizza-sauce').value;

    if (!pizzaType || !quantity || !size || !sauce) {
        showNotification('Please fill in all fields', 'warning');
        return;
    }

    const result = await apiCall('/order', 'POST', {
        type: pizzaType,
        quantity: parseInt(quantity),
        size,
        sauces: sauce
    });

    if (result && result.success) {
        showNotification(`Order created! Total: $${result.order.total.toFixed(2)}`, 'success');
        document.getElementById('quantity').value = '1';
        loadOrders();
        refreshGameState();
    }
}

async function loadOrders() {
    const result = await apiCall('/orders');
    if (result) {
        gameState.orders = result.orders;
        displayOrders();
    }
}

function displayOrders() {
    const pending = gameState.orders.filter(o => o.status === 'pending');
    const completed = gameState.orders.filter(o => o.status === 'completed');

    // Display pending orders
    const pendingList = document.getElementById('orders-list');
    if (pending.length === 0) {
        pendingList.innerHTML = '<p class="placeholder">No pending orders</p>';
    } else {
        pendingList.innerHTML = pending.map(order => `
            <div class="order-item">
                <div>
                    <h3>Order #${order.id}</h3>
                    <p>${order.description}</p>
                    <p><strong>Total:</strong> $${order.total.toFixed(2)}</p>
                </div>
                <div class="order-actions">
                    <span class="order-status status-${order.status}">${order.status.toUpperCase()}</span>
                    <button class="btn btn-success btn-small" onclick="updateOrderStatus(${order.id}, 'delivering')">
                        Deliver
                    </button>
                    <button class="btn btn-success btn-small" onclick="updateOrderStatus(${order.id}, 'completed')">
                        Complete
                    </button>
                </div>
            </div>
        `).join('');
    }

    // Display completed orders
    const historyList = document.getElementById('orders-history');
    if (completed.length === 0) {
        historyList.innerHTML = '<p class="placeholder">No completed orders</p>';
    } else {
        historyList.innerHTML = completed.map(order => `
            <div class="order-item">
                <div>
                    <h3>Order #${order.id}</h3>
                    <p>${order.description}</p>
                    <p><strong>Revenue:</strong> $${order.total.toFixed(2)}</p>
                </div>
                <span class="order-status status-completed">COMPLETED</span>
            </div>
        `).join('');
    }
}

async function updateOrderStatus(orderId, status) {
    const result = await apiCall(`/order/${orderId}/status`, 'PUT', { status });
    if (result && result.success) {
        showNotification(`Order status updated to ${status}`, 'success');
        loadOrders();
        refreshGameState();
    }
}

// ===== FLEET =====
async function loadAvailableVehicles() {
    const result = await apiCall('/vehicles');
    if (result) {
        const grid = document.getElementById('vehicles-grid');
        grid.innerHTML = Object.entries(result.available).map(([type, info]) => `
            <div class="vehicle-card">
                <h3>${type}</h3>
                <p>Speed: ${info.speed} km/h</p>
                <p class="cost">Cost: $${info.cost.toFixed(2)}</p>
                <button class="btn btn-primary btn-small" onclick="purchaseVehicle('${type}')">
                    Purchase
                </button>
            </div>
        `).join('');
    }
}

async function purchaseVehicle(vehicleType) {
    const result = await apiCall('/fleet/purchase', 'POST', { type: vehicleType });
    if (result && result.success) {
        showNotification(`Successfully purchased ${vehicleType}! Money: $${result.money.toFixed(2)}`, 'success');
        loadFleet();
        loadAvailableVehicles();
        refreshGameState();
    }
}

async function loadFleet() {
    const result = await apiCall('/fleet');
    if (result) {
        gameState.fleet = result.fleet;
        const fleetList = document.getElementById('fleet-list');
        
        if (result.fleet.length === 0) {
            fleetList.innerHTML = '<p class="placeholder">No vehicles purchased yet</p>';
        } else {
            fleetList.innerHTML = result.fleet.map(vehicle => `
                <div class="fleet-item">
                    <div>
                        <h3>${vehicle}</h3>
                        <p>Ready for delivery</p>
                    </div>
                </div>
            `).join('');
        }

        updateHeader();
    }
}

// ===== TEAM =====
async function loadAvailableEmployees() {
    const result = await apiCall('/employees/available');
    if (result) {
        const grid = document.getElementById('employees-grid');
        grid.innerHTML = Object.entries(result.available).map(([name, info]) => `
            <div class="employee-card">
                <h3>${name}</h3>
                <p>Experienced driver</p>
                <p class="salary">Salary: $${info.salary}/hour</p>
                <button class="btn btn-primary btn-small" onclick="hireEmployee('${name}')">
                    Hire
                </button>
            </div>
        `).join('');
    }
}

async function hireEmployee(name) {
    const result = await apiCall(`/hire/${name}`, 'POST');
    if (result && result.success) {
        showNotification(result.message, 'success');
        loadEmployees();
        loadAvailableEmployees();
        refreshGameState();
    }
}

async function fireEmployee(name) {
    if (!confirm(`Are you sure you want to fire ${name}?`)) {
        return;
    }

    const result = await apiCall(`/fire/${name}`, 'POST');
    if (result && result.success) {
        showNotification(result.message, 'success');
        loadEmployees();
        loadAvailableEmployees();
        refreshGameState();
    }
}

async function loadEmployees() {
    const result = await apiCall('/employees');
    if (result) {
        gameState.employees = result.employees;
        const teamList = document.getElementById('team-list');
        const totalSalary = document.getElementById('total-salary');

        if (result.count === 0) {
            teamList.innerHTML = '<p class="placeholder">No employees hired yet</p>';
        } else {
            teamList.innerHTML = result.employees.map(emp => `
                <div class="team-item">
                    <div>
                        <h3>${emp.name}</h3>
                        <p>Salary: $${emp.salary}/hour</p>
                    </div>
                    <div class="team-actions">
                        <button class="btn btn-danger btn-small" onclick="fireEmployee('${emp.name}')">
                            Fire
                        </button>
                    </div>
                </div>
            `).join('');
        }

        totalSalary.textContent = `$${result.total_salary_per_hour}.00`;
        updateHeader();
    }
}

// ===== GAME STATE & STATS =====
async function loadInitialData() {
    loadOrders();
    loadFleet();
    loadEmployees();
    refreshGameState();
}

async function refreshGameState() {
    const result = await apiCall('/game/stats');
    if (result) {
        gameState = { ...gameState, ...result.stats };
        updateHeader();
    }
}

function updateHeader() {
    document.getElementById('money').textContent = `$${gameState.money.toFixed(2)}`;
    document.getElementById('order-count').textContent = gameState.orders.length;
    document.getElementById('fleet-count').textContent = gameState.fleet.length;
    document.getElementById('staff-count').textContent = gameState.employees.length;
}

async function updateStats() {
    const result = await apiCall('/game/stats');
    if (result) {
        document.getElementById('stat-money').textContent = `$${result.stats.money.toFixed(2)}`;
        document.getElementById('stat-orders-completed').textContent = result.stats.orders_completed;
        
        const totalRevenue = result.orders_list ? 
            result.orders_list.reduce((sum, o) => o.status === 'completed' ? sum + o.total : sum, 0) : 
            0;
        document.getElementById('stat-revenue').textContent = `$${totalRevenue.toFixed(2)}`;
        
        document.getElementById('stat-pending').textContent = result.pending_orders;
        document.getElementById('stat-employees').textContent = result.employees_count;
        document.getElementById('stat-vehicles').textContent = result.fleet_count;
    }
}

// ===== NOTIFICATIONS =====
function showNotification(message, type = 'success') {
    const notification = document.getElementById('notification');
    notification.textContent = message;
    notification.className = `notification show ${type}`;

    setTimeout(() => {
        notification.classList.remove('show');
    }, 3000);
}

// ===== SETTINGS =====
async function resetGame() {
    if (!confirm('Are you sure? This will reset ALL progress!')) {
        return;
    }

    const result = await apiCall('/game/reset', 'POST');
    if (result && result.success) {
        showNotification('Game reset successfully!', 'success');
        gameState = {
            money: 1000,
            orders: [],
            employees: [],
            fleet: []
        };
        loadInitialData();
        switchTab('orders');
    }
}

// ===== UTILS =====
function formatCurrency(amount) {
    return `$${amount.toFixed(2)}`;
}

function formatTime(minutes) {
    if (minutes < 60) return `${minutes} min`;
    const hours = Math.floor(minutes / 60);
    const mins = minutes % 60;
    return `${hours}h ${mins}m`;
}
