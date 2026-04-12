class WaterTracker:
    def __init__(self, goal_ml):
        self.goal = goal_ml
        self.consumed = 0

    def add_water(self, amount):
        if amount <= 0:
            raise ValueError("A quantidade deve ser positiva.")
        self.consumed += amount
        return self.consumed

    def get_status(self):
        remaining = max(0, self.goal - self.consumed)
        return {"total": self.consumed, "remaining": remaining}