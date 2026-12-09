# Blackjack — Python

An object-oriented Blackjack game built from scratch in Python. This project focuses on object-oriented programming, algorithmic problem-solving, and application state management.

## Current Features

- Randomized 52-card deck generation
- Player and dealer hand management
- Dynamic hand scoring
- Automatic Ace value adjustment (1 or 11)
- Hit and stand functionality (stand logic in progress)
- Player bust detection
- Dealer hidden-card functionality
- Console-based user interface

## Project Architecture

The application is organized into four main classes:

| Class | Responsibility |
|---|---|
| `Game` | Coordinates game state and player interactions |
| `Deck` | Generates, shuffles, and distributes cards |
| `Player` | Manages player hands and calculates scores |
| `Dealer` | Inherits from Player and implements dealer-specific behavior |

## Technologies and Concepts

- Python 3
- Object-oriented programming
- Inheritance and polymorphism
- Object composition
- List comprehensions
- Lists and tuples
- Algorithm design
- Git and GitHub

## How to Run

Clone the repository:

```bash
git clone https://github.com/AlexanderBelsky/blackjack-python.git
cd blackjack-python
```

Run the application:

```bash
python3 "BlackJack Game.py"
```

## Development Roadmap

- [x] Deck generation and shuffling
- [x] Object-oriented game architecture
- [x] Dynamic Ace scoring algorithm
- [x] Player hit functionality
- [x] Bust detection
- [ ] Complete dealer decision-making
- [ ] Complete winner and tie determination
- [ ] Multiple rounds and game statistics
- [ ] Automated unit testing
- [ ] Code refactoring
- [ ] PyQt5 graphical user interface

## Project Status

Currently under active development as an independent software engineering learning project.

## Author

Alexander Belsky  
