from src.simulator import run_simulation, calculate_probabilities
from src.deck import draw_cards, create_deck
deck = create_deck()
player1_cards = draw_cards(deck, 2)
while True:
    player2_known_chr = input("Are the opponent's cards known? (y/n): \n").lower()
    if player2_known_chr == 'y':
        player2_cards = draw_cards(deck, 2)
        break
    elif player2_known_chr == 'n':
        player2_cards = []
        break
    else:
        print("Invalid. Please enter y or n")
while True:
    try:
        community_cards_count = int(input("How many community cards? \n"))
        if community_cards_count in [0, 3, 4, 5]:
            break
        else:
            print("Please enter a number between 3-5 or 0")
    except ValueError:
        print("Invalid. Please enter a valid number (0, 3, 4, 5)")
community_cards = draw_cards(deck, community_cards_count)
simulations = 1000
results = run_simulation(player1_cards, player2_cards, community_cards, simulations)
probabilities = calculate_probabilities(results)
print(f"Player 1 Cards: {player1_cards}")
if player2_known_chr == 'y':
    print(f"Player 2 Cards: {player2_cards}")  
else:
    print("Player 2 Cards: Unknown")
print(f"Community Cards: {community_cards}")
print()
print(f"Simulations: {simulations}")
print()
for winner, percentage in probabilities.items():
        print(f"{winner}: {percentage:.2f}%")
