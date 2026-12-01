from src.simulator import create_remaining_deck, simulate_once, simulate_unknown_opponent
from src.exact_simulator import run_exact_simulation, detect_guaranteed_outcome

player1 = ["Ace of Hearts", "King of Hearts"]
player2 = ["Queen of Clubs", "Queen of Spades"]

# Preflop
assert len(create_remaining_deck(player1, player2, [])) == 48

# Flop
community = ["Jack of Hearts", "7 of Clubs", "2 of Hearts"]
assert len(create_remaining_deck(player1, player2, community)) == 45

# Turn
community.append("9 of Diamonds")
assert len(create_remaining_deck(player1, player2, community)) == 44

# River
community.append("3 of Spades")
assert len(create_remaining_deck(player1, player2, community)) == 43

# Verify all known cards were removed
remaining_deck = create_remaining_deck(player1, player2, community)

for card in player1 + player2 + community:
    assert card not in remaining_deck

# Verify no duplicate cards
assert len(remaining_deck) == len(set(remaining_deck))

print("All remaining deck tests passed!")

from src.simulator import simulate_once

player1 = ["Ace of Hearts", "Ace of Clubs"]
player2 = ["King of Hearts", "King of Clubs"]

# Test 1: Known winner
community = ["2 of Hearts", "5 of Clubs", "8 of Spades",
             "Jack of Diamonds", "Queen of Hearts"]

assert simulate_once(player1, player2, community) == "Player 1 Wins"

# Test 2: Guaranteed tie
community = ["10 of Spades", "Jack of Spades", "Queen of Spades",
             "King of Spades", "Ace of Spades"]

assert simulate_once(player1, player2, community) == "Tie"

# Test 3: Randomized outcomes
valid_results = ["Player 1 Wins", "Player 2 Wins", "Tie"]

assert simulate_once(player1, player2, []) in valid_results

# Test 4: Flop simulation
community = ["2 of Hearts", "5 of Clubs", "8 of Spades"]

assert simulate_once(player1, player2, community) in valid_results

# Test 5: Original community cards remain unchanged
assert len(community) == 3

# Test 6: Turn simulation
community = ["2 of Hearts", "5 of Clubs", "8 of Spades",
             "Jack of Diamonds"]

assert simulate_once(player1, player2, community) in valid_results

print("All 6 single simulation tests passed!")

from src.simulator import run_simulation

player1 = ["Ace of Hearts", "Ace of Clubs"]
player2 = ["King of Hearts", "King of Clubs"]

# Test 1: 100 simulations
results = run_simulation(player1, player2, [], 100)
assert sum(results.values()) == 100

# Test 2: 1000 simulations
results = run_simulation(player1, player2, [], 1000)
assert sum(results.values()) == 1000

# Test 3: Guaranteed Player 1 victory
community = ["2 of Hearts", "5 of Clubs", "8 of Spades",
             "Jack of Diamonds", "Queen of Hearts"]

results = run_simulation(player1, player2, community, 100)
assert results["Player 1 Wins"] == 100

# Test 4: Guaranteed tie
community = ["10 of Spades", "Jack of Spades", "Queen of Spades",
             "King of Spades", "Ace of Spades"]

results = run_simulation(player1, player2, community, 100)
assert results["Tie"] == 100

print("All 4 Monte Carlo simulation tests passed!")

from src.simulator import calculate_probabilities

assert calculate_probabilities({
    "Player 1 Wins": 8200,
    "Player 2 Wins": 1750,
    "Tie": 50
}) == {"Player 1 Wins": 82.0, "Player 2 Wins": 17.5, "Tie": 0.5}

assert calculate_probabilities({
    "Player 1 Wins": 50,
    "Player 2 Wins": 50,
    "Tie": 0
}) == {"Player 1 Wins": 50.0, "Player 2 Wins": 50.0, "Tie": 0.0}

assert calculate_probabilities({
    "Player 1 Wins": 100,
    "Player 2 Wins": 0,
    "Tie": 0
}) == {"Player 1 Wins": 100.0, "Player 2 Wins": 0.0, "Tie": 0.0}

assert calculate_probabilities({
    "Player 1 Wins": 0,
    "Player 2 Wins": 0,
    "Tie": 100
}) == {"Player 1 Wins": 0.0, "Player 2 Wins": 0.0, "Tie": 100.0}

print("All 4 probability calculation tests passed!")

from src.simulator import simulate_unknown_opponent

player1 = ["Ace of Hearts", "Ace of Clubs"]
valid_results = ["Player 1 Wins", "Player 2 Wins", "Tie"]

# Test 1: Preflop
assert simulate_unknown_opponent(player1, []) in valid_results

# Test 2: Flop
community = ["2 of Hearts", "5 of Clubs", "8 of Spades"]
assert simulate_unknown_opponent(player1, community) in valid_results

# Test 3: Turn
community = ["2 of Hearts", "5 of Clubs", "8 of Spades",
             "Jack of Diamonds"]
assert simulate_unknown_opponent(player1, community) in valid_results

# Test 4: Guaranteed tie
community = ["10 of Spades", "Jack of Spades", "Queen of Spades",
             "King of Spades", "Ace of Spades"]
assert simulate_unknown_opponent(player1, community) == "Tie"

# Test 5: Guaranteed Player 1 victory
player1 = ["Ace of Hearts", "King of Hearts"]
community = ["Queen of Hearts", "Jack of Hearts", "10 of Hearts",
             "2 of Clubs", "3 of Diamonds"]
assert simulate_unknown_opponent(player1, community) == "Player 1 Wins"

# Test 6: Ensure community cards aren't modified
original = community.copy()
simulate_unknown_opponent(player1, community)
assert community == original

print("All 6 unknown opponent tests passed!")

player1 = ["Ace of Hearts", "Ace of Clubs"]

# Test 1: Unknown opponent, preflop
results = run_simulation(player1, [], [], 100)
assert sum(results.values()) == 100

# Test 2: Unknown opponent, flop
community = ["2 of Hearts", "5 of Clubs", "8 of Spades"]
results = run_simulation(player1, [], community, 100)
assert sum(results.values()) == 100

# Test 3: Guaranteed tie
community = ["10 of Spades", "Jack of Spades",
             "Queen of Spades", "King of Spades",
             "Ace of Spades"]
results = run_simulation(player1, [], community, 100)
assert results["Tie"] == 100

# Test 4: Guaranteed victory
player1 = ["Ace of Hearts", "King of Hearts"]
community = ["Queen of Hearts", "Jack of Hearts",
             "10 of Hearts", "2 of Clubs", "3 of Diamonds"]
results = run_simulation(player1, [], community, 100)
assert results["Player 1 Wins"] == 100

print("All 4 unknown opponent integration tests passed!")

from src.exact_simulator import run_exact_simulation

player1 = ["Ace of Hearts", "Ace of Clubs"]
player2 = ["King of Hearts", "King of Clubs"]

# Test 1: Flop — 990 possible boards
community = ["2 of Hearts", "5 of Clubs", "8 of Spades"]
results = run_exact_simulation(player1, player2, community)
assert sum(results.values()) == 990

# Test 2: Turn — 44 possible boards
community = ["2 of Hearts", "5 of Clubs", "8 of Spades",
             "Jack of Diamonds"]
results = run_exact_simulation(player1, player2, community)
assert sum(results.values()) == 44

# Test 3: Guaranteed Player 1 victory
community = ["2 of Hearts", "5 of Clubs", "8 of Spades",
             "Jack of Diamonds", "Queen of Hearts"]
results = run_exact_simulation(player1, player2, community)
assert results["Player 1 Wins"] == 1
assert sum(results.values()) == 1

# Test 4: Guaranteed tie
community = ["10 of Spades", "Jack of Spades",
             "Queen of Spades", "King of Spades",
             "Ace of Spades"]
results = run_exact_simulation(player1, player2, community)
assert results["Tie"] == 1

# Test 5: Deterministic results
community = ["2 of Hearts", "5 of Clubs", "8 of Spades"]
assert run_exact_simulation(player1, player2, community) == \
       run_exact_simulation(player1, player2, community)

# Test 6: Input preservation
original = community.copy()
run_exact_simulation(player1, player2, community)
assert community == original

print("All 6 exact enumeration tests passed!")

from src.exact_simulator import detect_guaranteed_outcome

# Test 1: Guaranteed Player 1 victory
player1 = ["Ace of Hearts", "King of Hearts"]
player2 = ["2 of Clubs", "3 of Clubs"]
community = ["Queen of Hearts", "Jack of Hearts",
             "10 of Hearts", "4 of Diamonds"]

assert detect_guaranteed_outcome(player1, player2, community) == "Player 1 Wins"

# Test 2: Guaranteed Player 2 victory
assert detect_guaranteed_outcome(player2, player1, community) == "Player 2 Wins"

# Test 3: Uncertain outcome
player1 = ["Ace of Hearts", "Ace of Clubs"]
player2 = ["King of Hearts", "King of Clubs"]
community = ["2 of Hearts", "5 of Clubs",
             "8 of Spades", "Jack of Diamonds"]

assert detect_guaranteed_outcome(player1, player2, community) is None

# Test 4: Guaranteed tie
community = ["10 of Spades", "Jack of Spades",
             "Queen of Spades", "King of Spades",
             "Ace of Spades"]

assert detect_guaranteed_outcome(player1, player2, community) == "Tie"

# Test 5: Input preservation
original = community.copy()
detect_guaranteed_outcome(player1, player2, community)
assert community == original

print("All 5 guaranteed outcome tests passed!")

# Test 1: Guaranteed Player 1 victory on turn
player1 = ["Ace of Hearts", "King of Hearts"]
player2 = ["2 of Clubs", "3 of Clubs"]
community = ["Queen of Hearts", "Jack of Hearts",
             "10 of Hearts", "4 of Diamonds"]

results = run_simulation(player1, player2, community, 10000)
assert results["Player 1 Wins"] == 10000
assert sum(results.values()) == 10000

# Test 2: Guaranteed Player 2 victory
results = run_simulation(player2, player1, community, 10000)
assert results["Player 2 Wins"] == 10000

# Test 3: Uncertain outcome falls back to Monte Carlo
player1 = ["Ace of Hearts", "Ace of Clubs"]
player2 = ["King of Hearts", "King of Clubs"]
community = ["2 of Hearts", "5 of Clubs",
             "8 of Spades", "Jack of Diamonds"]

results = run_simulation(player1, player2, community, 100)
assert sum(results.values()) == 100

# Test 4: Small simulation count
results = run_simulation(player1, player2, community, 10)
assert sum(results.values()) == 10

# Test 5: Unknown opponent still works
results = run_simulation(player1, [], community, 100)
assert sum(results.values()) == 100

print("All 5 optimization integration tests passed!")