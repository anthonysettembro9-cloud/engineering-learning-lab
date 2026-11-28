# Project 004 - Seven-Card Poker Evaluator

## Overview

A Python program that simulates a two-player Texas Hold'em showdown. The program deals two hole cards to each player and five shared community cards, evaluates all possible five-card combinations, and determines the winner.

This project expands upon Project 003 by introducing seven-card evaluation, detailed hand strength scoring, kickers, and tie-breaking logic.

## Features

- Generates a standard 52-card deck
- Randomly draws cards without duplicates
- Evaluates all 21 possible five-card combinations per player
- Recognizes all 10 poker hand categories
- Determines the strongest possible five-card hand
- Supports kickers and complete hand tie-breaking
- Handles ace-low and ace-high straights
- Compares two players' hands
- Detects ties
- Generates detailed, human-readable hand descriptions
- Includes automated tests and edge cases

## File Structure

| File | Purpose |
|---|---|
| main.py | Runs the two-player showdown simulation |
| deck.py | Creates the deck and draws cards |
| evaluator.py | Evaluates five-card poker hands |
| seven_card_evaluator.py | Handles seven-card evaluation, strength scoring, player comparisons, and descriptions |
| test_evaluator.py | Contains automated tests |
| README.md | Project documentation |

## How to Run

Requires Python 3. No external libraries are required.

```bash
python3 main.py
```

## Example Output

```text
Player 1 Cards:
Ace of Hearts
Ace of Clubs

Player 2 Cards:
King of Spades
Queen of Clubs

Community Cards:
King of Hearts
7 of Clubs
7 of Diamonds
2 of Spades
9 of Hearts

Player 1 best hand:
Two Pair, Aces and Sevens, King Kicker

Player 2 best hand:
Two Pair, Kings and Sevens, Queen Kicker

Player 1 Wins
```

## Testing

Run the automated test suite:

```bash
python3 test_evaluator.py
```

Tests cover:

- Hand category rankings
- All 10 hand strength categories
- Seven-card combination selection
- Kickers and tie-breakers
- Ace-low straights
- Competing full houses
- Player comparisons and ties
- Hand descriptions
- Rank naming and pluralization

## Concepts Learned

- Tuple creation and comparison
- Dictionary iteration
- List manipulation and sorting
- Combinations using itertools
- Modular programming
- Function composition
- F-string formatting
- Automated testing with assertions
- Edge-case detection
- Algorithm design
- Debugging and error handling

## Future Improvements

- Support for more than two players
- Flop, turn, and river simulation
- Hand probability calculations
- Monte Carlo simulations
- Graphical user interface

## Status

Completed.