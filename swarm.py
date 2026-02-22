import random
from rover import Rover
from config import FAILURE_PROBABILITY, TASKS

class Swarm:
    def __init__(self, num_rovers):
        self.rovers = [Rover(i, random.uniform(0, 50), random.uniform(0, 50))
                       for i in range(num_rovers)]
        self.leader = None

    def elect_leader(self):
        active_rovers = [r for r in self.rovers if r.is_active]
        if not active_rovers:
            print("No active rovers left.")
            return

        new_leader = max(active_rovers, key=lambda r: r.battery)

        if self.leader != new_leader:
            if self.leader:
                self.leader.is_leader = False

            self.leader = new_leader
            self.leader.is_leader = True
            print(f">>> Rover {self.leader.id} elected Leader (Battery: {self.leader.battery:.1f}%)")

    def allocate_tasks(self):
        active_rovers = [r for r in self.rovers if r.is_active and not r.is_leader]

        for rover in active_rovers:
            if not rover.task:
                rover.task = random.choice(TASKS)
                print(f"[Task] Rover {rover.id}: {rover.task}")

    def simulate_fault(self):
        if random.random() < FAILURE_PROBABILITY:
            active = [r for r in self.rovers if r.is_active]
            if active:
                failed = random.choice(active)
                failed.is_active = False
                print(f"!!! Rover {failed.id} FAILED !!!")

                if failed.is_leader:
                    print("Leader failed. Re-electing...")
                    self.leader = None

    def simulate_step(self):
        print("\n--- Simulation Step ---")

        self.simulate_fault()

        if self.leader is None or not self.leader.is_active:
            self.elect_leader()

        for rover in self.rovers:
            if rover.is_active:
                neighbors = rover.broadcast_status(self.rovers)
                rover.avoid_collision(neighbors)
                rover.consume_battery()

        self.allocate_tasks()
