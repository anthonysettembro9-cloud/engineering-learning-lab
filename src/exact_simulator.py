from itertools import combinations
from src.simulator import create_remaining_deck
from src.seven_card_evaluator import compare_hand

def run_exact_simulation(player1, player2, community_cards):
    remaining_deck = create_remaining_deck(player1, player2, community_cards)
    missing_cards = 5 - len(community_cards)
    possible_boards = combinations(remaining_deck, missing_cards)
    results = {
        "Player 1 Wins" : 0,
        "Player 2 Wins" : 0,
        "Tie" : 0
    }
    for board in possible_boards:
        board = list(board)
        complete_community_cards = community_cards + board
        winner = compare_hand(player1, player2, complete_community_cards)
        results[winner] += 1
    return results

def detect_guaranteed_outcome(player1, player2, community_cards):
    remaining_deck = create_remaining_deck(player1, player2, community_cards)
    missing_cards = 5 - len(community_cards)
    possible_boards = combinations(remaining_deck, missing_cards)
    first_outcome = None

    for board in possible_boards:
        board = list(board)
        completed_community_cards = community_cards + board
        winner = compare_hand(player1, player2, completed_community_cards)
        if first_outcome is None:
            first_outcome = winner
        elif first_outcome != winner:
            return None
    return first_outcome