import time
from src.simulator import run_simulation

player1_cards = ["Ace of Hearts", "King of Hearts"]
player2_cards = ["2 of Clubs", "3 of Clubs"]
community_cards = ["Queen of Hearts", "Jack of Hearts", "10 of Hearts", "4 of Diamonds"]
for simulations in [100, 1000, 10000, 100000, 1000000]:
    start = time.perf_counter()

    run_simulation(player1_cards, player2_cards, community_cards, simulations)

    end = time.perf_counter()
    elapsed = end - start
    simulations_per_seconds = simulations/elapsed
    print(f"Simulations: {simulations}")
    print(f"Execution time: {elapsed:.4f} seconds")
    print(f"Simulations per second: {simulations_per_seconds:.2f}")
   

