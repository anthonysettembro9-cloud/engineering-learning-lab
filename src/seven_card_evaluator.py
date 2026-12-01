from itertools import combinations
from src.evaluator import evaluate_hand, extract_ranks, convert_ranks, count_ranks

def generate_combinations(combined_hands):
    combintations_cards = list(combinations(combined_hands, 5))
    return combintations_cards

def get_hand_ranking(ranking):
    hand_scores = {
    "Royal Flush": 9,
    "Straight Flush": 8,
    "Four of a kind": 7,
    "Full House": 6,
    "Flush": 5,
    "Straight": 4,
    "Three of a kind": 3,
    "Two pair": 2,
    "One pair": 1,
    "High card": 0
}
    hand_score = hand_scores[ranking]
    return hand_score

def find_best_hand(combined_hand):
    card_combinations = generate_combinations(combined_hand)
    best_score = (-1,)
    best_hand = []
    for hand in card_combinations:
        ranking = evaluate_hand(hand)
        score = get_hand_strength(hand)
        if score > best_score:
            best_score = score
            best_hand = hand
            best_ranking = ranking
    return best_hand, best_ranking

def get_hand_strength(hand):
    rank = extract_ranks(hand)
    score = convert_ranks(rank)
    sorted_scores = sorted(score, reverse = True)
    sorted_scores = tuple(sorted_scores)
    ranking = evaluate_hand(hand)
    hand_score = get_hand_ranking(ranking)
    if hand_score == 1:
        rank_counts = count_ranks(score)
        kicker = []
        for rank, count in rank_counts.items():
            if count == 2:
                pair_rank = rank
            elif count == 1:
                kicker.append(rank)
        kicker = sorted(kicker, reverse=True)
        return (hand_score, pair_rank) + tuple(kicker)
    elif hand_score == 2:
        rank_counts = count_ranks(score)
        kicker = []
        pair_rank = []
        for rank, count in rank_counts.items():
            if count == 2:
                pair_rank.append(rank)
            elif count == 1:
                kicker.append(rank)
        kicker = sorted(kicker, reverse=True)
        pair_rank = sorted(pair_rank, reverse=True)
        pair_rank = tuple(pair_rank)
        return (hand_score,) + pair_rank + tuple(kicker)
    elif hand_score == 3:
        rank_counts = count_ranks(score)
        kicker = []
        for rank, count in rank_counts.items():
            if count == 3:
                pair_rank = rank
            elif count == 1:
                kicker.append(rank)
        kicker = sorted(kicker, reverse=True)
        return (hand_score, pair_rank) + tuple(kicker)
    elif hand_score == 4 or hand_score == 8:
        straight_strength = sorted_scores[0]
        if sorted_scores == (14, 5, 4, 3, 2):
            straight_strength = 5
        return (hand_score, straight_strength)
    elif hand_score == 6:
        rank_counts = count_ranks(score)
        for rank, count in rank_counts.items():
            if count == 3:
                triple_rank = rank
            elif count == 2:
                pair_rank = rank
        return (hand_score, triple_rank, pair_rank)
    elif hand_score == 7:
        rank_counts = count_ranks(score)
        kicker = []
        for rank, count in rank_counts.items():
            if count == 4:
                quad_rank = rank
            elif count == 1:
                kicker.append(rank)
        return (hand_score, quad_rank) + tuple(kicker)
    elif hand_score == 9:
        return (hand_score,)
    sorted_scores = (hand_score,) + sorted_scores
    return sorted_scores

def compare_hand(player1, player2, community_cards):
    combined_hand1 = player1 + community_cards
    combined_hand2 = player2 + community_cards
    player1_best_hand, ranking1 = find_best_hand(combined_hand1)
    player2_best_hand, ranking2 = find_best_hand(combined_hand2)
    player1_strength = get_hand_strength(player1_best_hand)
    player2_strength = get_hand_strength(player2_best_hand)
    if player1_strength > player2_strength:
        winner = "Player 1 Wins"
    elif player1_strength < player2_strength:
        winner = "Player 2 Wins"
    elif player1_strength == player2_strength:
        winner = "Tie"
    return winner

def rank_to_name(rank):
    rank_name = {
    14: "Ace",
    13: "King",
    12: "Queen",
    11: "Jack",
    10: "Ten",
    9: "Nine",
    8: "Eight",
    7: "Seven",
    6: "Six",
    5: "Five",
    4: "Four",
    3: "Three",
    2: "Two"
}
    name = rank_name[rank]
    return name

def describe_hand(hand):
    hand_strength = get_hand_strength(hand)
    category = hand_strength[0]
    if category == 0:
        highest_rank = hand_strength[1]
        name = rank_to_name(highest_rank)
        return f"{name}-high"
    elif category == 1:
        high_pair = hand_strength[1]
        highest_rank = hand_strength[2]
        pair_name = plural_rank(high_pair)
        kicker_name = rank_to_name(highest_rank)
        return f"Pair of {pair_name}, {kicker_name} Kicker"
    elif category == 2:
        highest_pair = hand_strength[1]
        lowest_pair = hand_strength[2]
        highest_rank = hand_strength[3]
        high_pair_name = plural_rank(highest_pair)
        low_pair_name = plural_rank(lowest_pair)
        kicker_name = rank_to_name(highest_rank)
        return f"Two Pair, {high_pair_name} and {low_pair_name}, {kicker_name} Kicker"
    elif category == 3:
        triple_rank = hand_strength[1]
        highest_rank = hand_strength[2]
        triple_name = plural_rank(triple_rank)
        kicker_name = rank_to_name(highest_rank)
        return f"Three {triple_name}, {kicker_name} Kicker"
    elif category == 4:
        straight_rank = hand_strength[1]
        straight_name = rank_to_name(straight_rank)
        return f"{straight_name}-high Straight"
    elif category == 5:
        flush_rank = hand_strength[1]
        flush_name = rank_to_name(flush_rank)
        return f"{flush_name}-high Flush"
    elif category == 6:
        triple_rank = hand_strength[1]
        double_rank = hand_strength[2]
        triple_name = plural_rank(triple_rank)
        double_name = plural_rank(double_rank)
        return f"{triple_name} Full of {double_name}"
    elif category == 7:
        quad_rank = hand_strength[1]
        kicker = hand_strength[2]
        quad_name = plural_rank(quad_rank)
        kicker_name = rank_to_name(kicker)
        return f"Four {quad_name}, {kicker_name} Kicker"
    elif category == 8:
        straight_rank = hand_strength[1]
        straight_name = rank_to_name(straight_rank)
        return f"{straight_name}-high Straight Flush"
    elif category == 9:
        return "Royal Flush"

def plural_rank(rank):
    rank_name = rank_to_name(rank)
    if rank_name == "Six":
        rank_name += "es"
    else:
        rank_name += "s"
    return rank_name