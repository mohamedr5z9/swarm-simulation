import math
import random
from config import COMMUNICATION_RANGE, SAFE_DISTANCE

class Rover:
    def __init__(self, rover_id, x, y):
        self.id = rover_id
        self.x = x
        self.y = y
        self.is_leader = False
        self.is_active = True
        self.battery = random.uniform(50, 100)
        self.communication_range = COMMUNICATION_RANGE
        self.task = None

    def distance_to(self, other_rover):
        return math.hypot(self.x - other_rover.x, self.y - other_rover.y)

    def broadcast_status(self, swarm):
        if not self.is_active:
            return []
        
        neighbors = []
        for rover in swarm:
            if rover.id != self.id and rover.is_active:
                if self.distance_to(rover) <= self.communication_range:
                    neighbors.append(rover)
        return neighbors

    def avoid_collision(self, neighbors):
        for neighbor in neighbors:
            if self.distance_to(neighbor) < SAFE_DISTANCE:
                self.x += random.uniform(-1, 1)
                self.y += random.uniform(-1, 1)
                print(f"[Collision Avoidance] Rover {self.id} avoided Rover {neighbor.id}")

    def consume_battery(self):
        self.battery -= random.uniform(0.5, 2.0)
        if self.battery <= 0:
            self.is_active = False
