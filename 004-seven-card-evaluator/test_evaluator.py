from seven_card_evaluator import get_hand_ranking, find_best_hand, get_hand_strength, compare_hand, rank_to_name, describe_hand, plural_rank

assert get_hand_ranking("Royal Flush") == 9
assert get_hand_ranking("Straight Flush") == 8
assert get_hand_ranking("Four of a kind") == 7
assert get_hand_ranking("Full House") == 6
assert get_hand_ranking("Flush") == 5
assert get_hand_ranking("Straight") == 4
assert get_hand_ranking("Three of a kind") == 3
assert get_hand_ranking("Two pair") == 2
assert get_hand_ranking("One pair") == 1
assert get_hand_ranking("High card") == 0

print("All 10 ranking tests passed!")

# Full house
cards = ["Ace of Hearts", "Ace of Clubs", "Ace of Spades",
         "King of Hearts", "King of Clubs", "7 of Diamonds", "2 of Spades"]

best_hand, best_ranking = find_best_hand(cards)
print(best_hand)
print(best_ranking)

# Royal flush
cards = ["Ace of Hearts", "King of Hearts", "Queen of Hearts",
         "Jack of Hearts", "10 of Hearts", "7 of Clubs", "2 of Spades"]

best_hand, best_ranking = find_best_hand(cards)
print(best_hand)
print(best_ranking)

# Two pair
cards = ["6 of Hearts", "6 of Clubs", "2 of Hearts",
         "2 of Clubs", "King of Hearts", "Queen of Diamonds", "7 of Spades"]

best_hand, best_ranking = find_best_hand(cards)
print(best_hand)
print(best_ranking)

assert get_hand_strength(["Ace of Hearts", "King of Clubs", "9 of Spades", "5 of Hearts", "2 of Diamonds"]) == (0, 14, 13, 9, 5, 2)

assert get_hand_strength(["King of Hearts", "Queen of Clubs", "8 of Spades", "6 of Hearts", "3 of Diamonds"]) == (0, 13, 12, 8, 6, 3)

assert get_hand_strength(["8 of Hearts", "Ace of Clubs", "10 of Spades", "2 of Hearts", "4 of Diamonds"]) == (0, 14, 10, 8, 4, 2)

print("All 3 high card strength tests passed!")

assert get_hand_strength(["Ace of Hearts", "Ace of Clubs", "King of Spades", "9 of Hearts", "2 of Diamonds"]) == (1, 14, 13, 9, 2)

assert get_hand_strength(["Ace of Hearts", "7 of Clubs", "King of Spades", "7 of Hearts", "4 of Diamonds"]) == (1, 7, 14, 13, 4)

assert get_hand_strength(["2 of Hearts", "Ace of Clubs", "King of Spades", "Queen of Hearts", "2 of Diamonds"]) == (1, 2, 14, 13, 12)

assert get_hand_strength(["King of Hearts", "5 of Clubs", "King of Spades", "9 of Hearts", "3 of Diamonds"]) == (1, 13, 9, 5, 3)

print("All 4 one-pair strength tests passed!")

assert get_hand_strength(["Ace of Hearts", "Ace of Clubs", "7 of Spades", "7 of Hearts", "King of Diamonds"]) == (2, 14, 7, 13)

assert get_hand_strength(["2 of Hearts", "6 of Clubs", "2 of Spades", "King of Hearts", "6 of Diamonds"]) == (2, 6, 2, 13)

assert get_hand_strength(["Queen of Hearts", "King of Clubs", "Queen of Spades", "King of Hearts", "Ace of Diamonds"]) == (2, 13, 12, 14)

assert get_hand_strength(["3 of Hearts", "3 of Clubs", "2 of Spades", "2 of Hearts", "5 of Diamonds"]) == (2, 3, 2, 5)

print("All 4 two-pair strength tests passed!")

assert get_hand_strength(["7 of Hearts", "7 of Clubs", "7 of Spades", "Ace of Hearts", "King of Diamonds"]) == (3, 7, 14, 13)

assert get_hand_strength(["Ace of Hearts", "Ace of Clubs", "Ace of Spades", "9 of Hearts", "2 of Diamonds"]) == (3, 14, 9, 2)

assert get_hand_strength(["2 of Hearts", "King of Clubs", "2 of Spades", "Queen of Hearts", "2 of Diamonds"]) == (3, 2, 13, 12)

assert get_hand_strength(["Jack of Hearts", "5 of Clubs", "Jack of Spades", "8 of Hearts", "Jack of Diamonds"]) == (3, 11, 8, 5)

print("All 4 three-of-a-kind strength tests passed!")

assert get_hand_strength(["5 of Hearts", "6 of Clubs", "7 of Spades", "8 of Hearts", "9 of Diamonds"]) == (4, 9)

assert get_hand_strength(["6 of Hearts", "7 of Clubs", "8 of Spades", "9 of Hearts", "10 of Diamonds"]) == (4, 10)

assert get_hand_strength(["10 of Hearts", "Jack of Clubs", "Queen of Spades", "King of Hearts", "Ace of Diamonds"]) == (4, 14)

assert get_hand_strength(["Ace of Hearts", "2 of Clubs", "3 of Spades", "4 of Hearts", "5 of Diamonds"]) == (4, 5)

print("All 4 straight strength tests passed!")

assert get_hand_strength(["Ace of Hearts", "King of Hearts", "9 of Hearts", "5 of Hearts", "2 of Hearts"]) == (5, 14, 13, 9, 5, 2)

assert get_hand_strength(["King of Spades", "Queen of Spades", "8 of Spades", "6 of Spades", "3 of Spades"]) == (5, 13, 12, 8, 6, 3)

assert get_hand_strength(["7 of Clubs", "Ace of Clubs", "10 of Clubs", "2 of Clubs", "4 of Clubs"]) == (5, 14, 10, 7, 4, 2)

print("All 3 flush strength tests passed!")

assert get_hand_strength(["Ace of Hearts", "Ace of Clubs", "Ace of Spades", "King of Hearts", "King of Diamonds"]) == (6, 14, 13)

assert get_hand_strength(["7 of Hearts", "Ace of Clubs", "7 of Spades", "Ace of Hearts", "7 of Diamonds"]) == (6, 7, 14)

assert get_hand_strength(["King of Hearts", "King of Clubs", "Queen of Spades", "Queen of Hearts", "Queen of Diamonds"]) == (6, 12, 13)

assert get_hand_strength(["2 of Hearts", "3 of Clubs", "2 of Spades", "3 of Hearts", "2 of Diamonds"]) == (6, 2, 3)

print("All 4 full-house strength tests passed!")

assert get_hand_strength(["Ace of Hearts", "Ace of Clubs", "Ace of Spades", "Ace of Diamonds", "King of Hearts"]) == (7, 14, 13)

assert get_hand_strength(["7 of Hearts", "7 of Clubs", "Ace of Spades", "7 of Spades", "7 of Diamonds"]) == (7, 7, 14)

assert get_hand_strength(["2 of Hearts", "King of Clubs", "2 of Spades", "2 of Clubs", "2 of Diamonds"]) == (7, 2, 13)

assert get_hand_strength(["Jack of Hearts", "Jack of Clubs", "Jack of Spades", "5 of Hearts", "Jack of Diamonds"]) == (7, 11, 5)

print("All 4 four-of-a-kind strength tests passed!")

assert get_hand_strength(["5 of Hearts", "6 of Hearts", "7 of Hearts", "8 of Hearts", "9 of Hearts"]) == (8, 9)

assert get_hand_strength(["6 of Spades", "7 of Spades", "8 of Spades", "9 of Spades", "10 of Spades"]) == (8, 10)

assert get_hand_strength(["Ace of Clubs", "2 of Clubs", "3 of Clubs", "4 of Clubs", "5 of Clubs"]) == (8, 5)

print("All 3 straight flush strength tests passed!")

assert get_hand_strength(["Ace of Hearts", "King of Hearts", "Queen of Hearts", "Jack of Hearts", "10 of Hearts"]) == (9,)

assert get_hand_strength(["10 of Spades", "Queen of Spades", "Ace of Spades", "Jack of Spades", "King of Spades"]) == (9,)

print("All 2 royal flush strength tests passed!")

# Three available pairs
cards = ["2 of Hearts", "2 of Clubs", "6 of Hearts",
         "6 of Clubs", "King of Hearts", "King of Clubs",
         "Ace of Spades"]

best_hand, best_ranking = find_best_hand(cards)
assert get_hand_strength(best_hand) == (2, 13, 6, 14)

# Two available triples
cards = ["7 of Hearts", "7 of Clubs", "7 of Spades",
         "Ace of Hearts", "Ace of Clubs", "Ace of Spades",
         "2 of Diamonds"]

best_hand, best_ranking = find_best_hand(cards)
assert get_hand_strength(best_hand) == (6, 14, 7)

# Six consecutive ranks
cards = ["4 of Hearts", "5 of Clubs", "6 of Spades",
         "7 of Hearts", "8 of Diamonds", "9 of Clubs",
         "King of Spades"]

best_hand, best_ranking = find_best_hand(cards)
assert get_hand_strength(best_hand) == (4, 9)

# Six cards of the same suit
cards = ["2 of Hearts", "5 of Hearts", "7 of Hearts",
         "9 of Hearts", "King of Hearts", "Ace of Hearts",
         "3 of Clubs"]

best_hand, best_ranking = find_best_hand(cards)
assert get_hand_strength(best_hand) == (5, 14, 13, 9, 7, 5)

# Four of a kind with multiple kickers
cards = ["7 of Hearts", "7 of Clubs", "7 of Spades",
         "7 of Diamonds", "5 of Hearts", "King of Clubs",
         "Ace of Spades"]

best_hand, best_ranking = find_best_hand(cards)
assert get_hand_strength(best_hand) == (7, 7, 14)

# Best five high cards
cards = ["2 of Hearts", "4 of Clubs", "6 of Spades",
         "8 of Hearts", "10 of Diamonds", "Queen of Clubs",
         "Ace of Spades"]

best_hand, best_ranking = find_best_hand(cards)
assert get_hand_strength(best_hand) == (0, 14, 12, 10, 8, 6)

# Ace-low versus six-high straight
cards = ["Ace of Hearts", "2 of Clubs", "3 of Spades",
         "4 of Hearts", "5 of Diamonds", "6 of Clubs",
         "King of Spades"]

best_hand, best_ranking = find_best_hand(cards)
assert get_hand_strength(best_hand) == (4, 6)

print("All 7 seven-card tie-breaking tests passed!")

# Test 1: Pair of aces beats pair of kings
community = ["2 of Hearts", "5 of Clubs", "8 of Spades",
             "Jack of Diamonds", "Queen of Hearts"]

player1 = ["Ace of Hearts", "Ace of Clubs"]
player2 = ["King of Hearts", "King of Clubs"]

assert compare_hand(player1, player2, community) == "Player 1 Wins"

# Test 2: Three of a kind beats two pair
community = ["7 of Hearts", "7 of Clubs", "2 of Spades",
             "9 of Diamonds", "Queen of Hearts"]

player1 = ["Ace of Hearts", "Ace of Clubs"]
player2 = ["7 of Spades", "King of Clubs"]

assert compare_hand(player1, player2, community) == "Player 2 Wins"

# Test 3: Same pair, different kickers
community = ["7 of Hearts", "7 of Clubs", "2 of Spades",
             "5 of Diamonds", "9 of Hearts"]

player1 = ["Ace of Hearts", "Jack of Clubs"]
player2 = ["King of Hearts", "Jack of Spades"]

assert compare_hand(player1, player2, community) == "Player 1 Wins"

# Test 4: Both players play the board
community = ["10 of Hearts", "Jack of Hearts", "Queen of Hearts",
             "King of Hearts", "Ace of Hearts"]

player1 = ["2 of Clubs", "5 of Spades"]
player2 = ["Ace of Clubs", "Ace of Spades"]

assert compare_hand(player1, player2, community) == "Tie"

# Test 5: Identical strength with different suits
community = ["7 of Hearts", "7 of Clubs", "2 of Spades",
             "5 of Diamonds", "9 of Hearts"]

player1 = ["Ace of Hearts", "King of Clubs"]
player2 = ["Ace of Spades", "King of Diamonds"]

assert compare_hand(player1, player2, community) == "Tie"

print("All 5 player comparison tests passed!")

assert rank_to_name(14) == "Ace"
assert rank_to_name(13) == "King"
assert rank_to_name(11) == "Jack"
assert rank_to_name(7) == "Seven"
assert rank_to_name(2) == "Two"

print("All 5 rank name tests passed!")

assert describe_hand(["Ace of Hearts", "King of Clubs", "9 of Spades", "5 of Hearts", "2 of Diamonds"]) == "Ace-high"

assert describe_hand(["King of Hearts", "Queen of Clubs", "8 of Spades", "6 of Hearts", "3 of Diamonds"]) == "King-high"

print("High-card description tests passed!")

assert describe_hand(["7 of Hearts", "7 of Clubs", "Ace of Spades", "King of Hearts", "4 of Diamonds"]) == "Pair of Sevens, Ace Kicker"

assert describe_hand(["King of Hearts", "King of Clubs", "9 of Spades", "5 of Hearts", "2 of Diamonds"]) == "Pair of Kings, Nine Kicker"

print("One-pair description tests passed!")

assert describe_hand(["King of Hearts", "King of Clubs", "Jack of Spades", "Jack of Hearts", "Ace of Diamonds"]) == "Two Pair, Kings and Jacks, Ace Kicker"

assert describe_hand(["Ace of Hearts", "Ace of Clubs", "7 of Spades", "7 of Hearts", "King of Diamonds"]) == "Two Pair, Aces and Sevens, King Kicker"

assert describe_hand(["9 of Hearts", "9 of Clubs", "2 of Spades", "2 of Hearts", "Queen of Diamonds"]) == "Two Pair, Nines and Twos, Queen Kicker"

print("All 3 two-pair description tests passed!")

assert describe_hand(["7 of Hearts", "7 of Clubs", "7 of Spades", "Ace of Hearts", "King of Diamonds"]) == "Three Sevens, Ace Kicker"

assert describe_hand(["Ace of Hearts", "Ace of Clubs", "Ace of Spades", "9 of Hearts", "2 of Diamonds"]) == "Three Aces, Nine Kicker"

assert describe_hand(["Queen of Hearts", "Queen of Clubs", "Queen of Spades", "King of Hearts", "Jack of Diamonds"]) == "Three Queens, King Kicker"

print("All 3 three-of-a-kind description tests passed!")

# Straight descriptions
assert describe_hand(["5 of Hearts", "6 of Clubs", "7 of Spades", "8 of Hearts", "9 of Diamonds"]) == "Nine-high Straight"

assert describe_hand(["Ace of Hearts", "2 of Clubs", "3 of Spades", "4 of Hearts", "5 of Diamonds"]) == "Five-high Straight"

assert describe_hand(["10 of Hearts", "Jack of Clubs", "Queen of Spades", "King of Hearts", "Ace of Diamonds"]) == "Ace-high Straight"

print("All 3 straight description tests passed!")

# Flush descriptions
assert describe_hand(["Ace of Hearts", "King of Hearts", "9 of Hearts", "5 of Hearts", "2 of Hearts"]) == "Ace-high Flush"

assert describe_hand(["Queen of Spades", "10 of Spades", "8 of Spades", "6 of Spades", "3 of Spades"]) == "Queen-high Flush"

assert describe_hand(["9 of Clubs", "7 of Clubs", "6 of Clubs", "4 of Clubs", "2 of Clubs"]) == "Nine-high Flush"

print("All 3 flush description tests passed!")

# Full house descriptions
assert describe_hand(["Ace of Hearts", "Ace of Clubs", "Ace of Spades", "King of Hearts", "King of Diamonds"]) == "Aces Full of Kings"

assert describe_hand(["7 of Hearts", "7 of Clubs", "7 of Spades", "Ace of Hearts", "Ace of Diamonds"]) == "Sevens Full of Aces"

assert describe_hand(["Queen of Hearts", "Queen of Clubs", "Queen of Spades", "Jack of Hearts", "Jack of Diamonds"]) == "Queens Full of Jacks"

print("All 3 full-house description tests passed!")

# Four-of-a-kind descriptions
assert describe_hand(["7 of Hearts", "7 of Clubs", "7 of Spades", "7 of Diamonds", "Ace of Hearts"]) == "Four Sevens, Ace Kicker"

assert describe_hand(["Ace of Hearts", "Ace of Clubs", "Ace of Spades", "Ace of Diamonds", "King of Hearts"]) == "Four Aces, King Kicker"

assert describe_hand(["Jack of Hearts", "Jack of Clubs", "Jack of Spades", "Jack of Diamonds", "5 of Hearts"]) == "Four Jacks, Five Kicker"

print("All 3 four-of-a-kind description tests passed!")

# Straight flush descriptions
assert describe_hand(["5 of Hearts", "6 of Hearts", "7 of Hearts", "8 of Hearts", "9 of Hearts"]) == "Nine-high Straight Flush"

assert describe_hand(["9 of Spades", "10 of Spades", "Jack of Spades", "Queen of Spades", "King of Spades"]) == "King-high Straight Flush"

assert describe_hand(["Ace of Clubs", "2 of Clubs", "3 of Clubs", "4 of Clubs", "5 of Clubs"]) == "Five-high Straight Flush"

print("All 3 straight flush description tests passed!")

# Royal flush descriptions
assert describe_hand(["Ace of Hearts", "King of Hearts", "Queen of Hearts", "Jack of Hearts", "10 of Hearts"]) == "Royal Flush"

assert describe_hand(["10 of Spades", "Queen of Spades", "Ace of Spades", "Jack of Spades", "King of Spades"]) == "Royal Flush"

print("All 2 royal flush description tests passed!")

assert plural_rank(14) == "Aces"
assert plural_rank(13) == "Kings"
assert plural_rank(6) == "Sixes"
assert plural_rank(7) == "Sevens"
assert plural_rank(2) == "Twos"

print("All 5 plural rank tests passed!")

# Pair of sixes
assert describe_hand(["6 of Hearts", "6 of Clubs", "Ace of Spades", "King of Hearts", "2 of Diamonds"]) == "Pair of Sixes, Ace Kicker"

# Two pair involving sixes
assert describe_hand(["King of Hearts", "King of Clubs", "6 of Spades", "6 of Hearts", "Ace of Diamonds"]) == "Two Pair, Kings and Sixes, Ace Kicker"

# Three sixes
assert describe_hand(["6 of Hearts", "6 of Clubs", "6 of Spades", "King of Hearts", "2 of Diamonds"]) == "Three Sixes, King Kicker"

# Full house
assert describe_hand(["6 of Hearts", "6 of Clubs", "6 of Spades", "Ace of Hearts", "Ace of Diamonds"]) == "Sixes Full of Aces"

# Four sixes
assert describe_hand(["6 of Hearts", "6 of Clubs", "6 of Spades", "6 of Diamonds", "Ace of Hearts"]) == "Four Sixes, Ace Kicker"

# Six remains singular when used as a kicker
assert describe_hand(["King of Hearts", "King of Clubs", "6 of Spades", "4 of Hearts", "2 of Diamonds"]) == "Pair of Kings, Six Kicker"

print("All 6 pluralization integration tests passed!")