from deck import create_deck, draw_cards
from seven_card_evaluator import find_best_hand, describe_hand, compare_hand

deck = create_deck()
player1_cards = draw_cards(deck, 2)
player2_cards = draw_cards(deck, 2)
community_cards = draw_cards(deck, 5)
combined_hand1 = player1_cards + community_cards
combined_hand2 = player2_cards + community_cards
print("Player 1 Cards:")
for card in player1_cards:
    print(card)
print("Player 2 Cards:")
for card in player2_cards:
    print(card)
print("Community Cards:")
for card in community_cards:
    print(card)
best_hand1, best_ranking1 = find_best_hand(combined_hand1)
best_hand2, best_ranking2 = find_best_hand(combined_hand2)
player1_described_hand = describe_hand(best_hand1)
player2_described_hand = describe_hand(best_hand2)
print("Player 1 best hand:")
print(player1_described_hand)
print("Player 2 best hand:")
print(player2_described_hand)
winner = compare_hand(player1_cards, player2_cards, community_cards)
print(winner)