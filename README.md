# War Card Game

My very first Python implementation of the classic card game called **War**, built as a project to practise object-oriented programming and recursion.

## What is war?

War is a simple two-player card game with no real strategy or decision-making — the entire game is decided by the luck of the shuffle. It's traditionally played with a standard 52-card deck, split evenly between two players (26 cards each). Despite having no choices to make, War is a great programming exercise because of its two central challenges: managing evolving state cleanly, and handling the recursive "war" mechanic when players tie.

This project actually helped me learn why objects can be a very useful tool for persistent memory usuage and how to use the dreaded "self" keyword in the context of OOP in Python. Furthermore it helped me get familiar with return types and how the return keyword interacts with itself in a recursive call.

### Standard rules

1. The deck is shuffled and dealt evenly between two players. Each player's hand acts as a queue — cards are drawn from the top and won cards are added to the bottom.
2. Each round, both players reveal (draw) the top card of their hand.
3. Whoever reveals the **higher-ranked card** wins the round and takes both cards, placing them at the bottom of their own hand.
4. If the two revealed cards are **equal rank**, it's a tie — this triggers a **"war"**.
5. In a war, each player lays down a fixed number of cards face-down, then one more card face-up. The face-up cards are compared:
   - If one is higher, that player wins **everything** laid down during the war (both players' face-down cards and both face-up cards).
   - If the face-up cards **also tie**, the war repeats — laying down more cards and growing the pot — until someone wins.
6. If a player doesn't have enough cards left to participate in a war, they immediately lose the game.
7. The game ends when one player holds all 52 cards (or the opponent runs out).

## Project structure

| File | Responsibility |
|---|---|
| `card.py` | Defines a single playing card — its rank, suit, and how it displays itself. |
| `deck.py` | Builds, shuffles, and deals a full 52-card deck. |
| `Player.py` | Represents one player — their name and current hand. |
| `Game.py` | Contains all game logic: comparing cards, resolving rounds, and handling wars. |
| `main.py` | Ties everything together: builds the deck, deals hands, and runs the game loop. |

