"""Employee management for pizza delivery business."""

AVAILABLE_EMPLOYEES = {
    "John": 20,      # salary per hour
    "Max": 18,
    "Adam": 23,
    "Nick": 15
}


class Hire:
    """Represents an employee that can be hired."""
    
    def __init__(self, name: str):
        if name not in AVAILABLE_EMPLOYEES:
            raise ValueError(f"{name} not available for hire")
        self.name = name
        self.salary = AVAILABLE_EMPLOYEES[name]
    
    def to_dict(self):
        """Return hire information as dictionary."""
        return {
            "name": self.name,
            "salary": self.salary
        }


class Hires:
    """Manages the team of employees."""
    
    def __init__(self):
        self.employees = []
    
    def add(self, hire: Hire) -> str:
        """Add an employee to the team."""
        if hire.name not in [e.name for e in self.employees]:
            self.employees.append(hire)
            return f"{hire.name} hired!"
        return f"{hire.name} already hired!"
    
    def remove(self, name: str) -> str:
        """Remove an employee from the team."""
        for i, emp in enumerate(self.employees):
            if emp.name == name:
                self.employees.pop(i)
                return f"{name} fired!"
        return f"{name} not in team!"
    
    def get_all(self) -> list:
        """Get all employees."""
        return [emp.to_dict() for emp in self.employees]
    
    def get_count(self) -> int:
        """Get total number of employees."""
        return len(self.employees)
    
    def get_total_salary(self) -> int:
        """Calculate total salary cost per hour."""
        return sum(emp.salary for emp in self.employees)
