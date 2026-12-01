from src.deck import create_deck, draw_cards
from src.seven_card_evaluator import compare_hand

def create_remaining_deck(player1, player2, community_cards):
    deck = create_deck()
    cards_in_play = player1 + player2 + community_cards
    for card in cards_in_play:
        deck.remove(card)
    return deck

def simulate_once(player1, player2, community_cards):
    deck = create_remaining_deck(player1, player2, community_cards)
    remaining_community_cards_count = 5 - len(community_cards)
    newly_drawn_community_cards = draw_cards(deck, remaining_community_cards_count)
    completed_community_cards = community_cards + newly_drawn_community_cards
    winner = compare_hand(player1, player2, completed_community_cards)
    return winner

def run_simulation(player1, player2, community_cards, simulations):
    from src.exact_simulator import detect_guaranteed_outcome
    results = {
        "Player 1 Wins" : 0,
        "Player 2 Wins" : 0,
        "Tie" : 0
    }
    if len(community_cards) == 5 and len(player2) == 2:
        winner = simulate_once(player1, player2, community_cards) 
        results[winner] = simulations
        return results
    if len(community_cards) == 4 and len(player2) == 2 and simulations > 44:
        check_guaranteed_outcome = detect_guaranteed_outcome(player1, player2, community_cards)
        if check_guaranteed_outcome is not None:
            results[check_guaranteed_outcome] = simulations
            return results

    for i in range(simulations):
            if player2 == []:
                winner = simulate_unknown_opponent(player1, community_cards)
            else:
                winner = simulate_once(player1, player2, community_cards)
            results[winner] += 1
    return results

def calculate_probabilities(results):
    simulation_count = sum(results.values())
    probabilities = {}
    for winner, count in results.items():
        percentage = (count / simulation_count) * 100
        probabilities[winner] = percentage
    return probabilities

def simulate_unknown_opponent(player1, community_cards):
    deck = create_remaining_deck(player1, [], community_cards)
    player2_cards = draw_cards(deck, 2)
    remaining_community_cards = draw_cards(deck, 5 - len(community_cards))
    completed_community_cards = community_cards + remaining_community_cards
    winner = compare_hand(player1, player2_cards, completed_community_cards)
    return winner

