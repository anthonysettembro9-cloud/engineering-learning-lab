from src.simulator import run_simulation, calculate_probabilities
from src.exact_simulator import run_exact_simulation
import matplotlib.pyplot as plt


player1_cards = ["Ace of Spades", "3 of Diamonds"]
player2_cards = ["7 of Hearts", "5 of Spades"]
community_cards = ["10 of Spades", "5 of Hearts", "Jack of Spades"]
simulation_counts = []
player1_estimates = []
player1_errors = []

exact_simulation = run_exact_simulation(player1_cards, player2_cards, community_cards)
exact_probabilities = calculate_probabilities(exact_simulation)
for simulations in [100, 1000, 10000, 100000]:
    simulation_results = run_simulation(player1_cards, player2_cards, community_cards, simulations)
    estimated_probabilites = calculate_probabilities(simulation_results)
    print(f"\n Simulations: {simulations}")
    simulation_counts.append(simulations)
    player1_estimate = estimated_probabilites["Player 1 Wins"]
    player1_exact = exact_probabilities["Player 1 Wins"]
    player1_estimates.append(player1_estimate)
    player1_errors.append(abs(player1_estimate - player1_exact))

    for winner, percentage in estimated_probabilites.items():
        exact = exact_probabilities[winner]
        error = abs(percentage - exact)

        print(f"{winner}:")
        print(f"Estimated: {percentage:.4f}%")
        print(f"Exact: {exact:.4f}%")
        print(f"Error: {error:.4f} percentage points")
plt.plot(simulation_counts, player1_estimates, marker="o", label="Monte Carlo Estimate")
plt.title("Monte Carlo Convergence")
plt.xlabel("Number of SImulations")
plt.ylabel("Win Probability (%)")
plt.xscale("log")
plt.axhline(y=player1_exact, linestyle="--", label="Exact Probability")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("visualizations/monte_carlo_convergence.png", dpi=300)
plt.figure()

plt.plot(simulation_counts, player1_errors, marker="o", label="Absolute Error")
plt.title("Monte Carlo Absolute Errors")
plt.xlabel("Number of SImulations")
plt.ylabel("Absolute Error (Percentage Points)")
plt.xscale("log")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("visualizations/monte_carlo_error.png", dpi=300)

plt.show()