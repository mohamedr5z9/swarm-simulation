import time
from swarm import Swarm

if __name__ == "__main__":
    print("Swarm Intelligence Simulation Started")

    swarm = Swarm(num_rovers=5)

    for step in range(5):
        swarm.simulate_step()
        time.sleep(1.5)
