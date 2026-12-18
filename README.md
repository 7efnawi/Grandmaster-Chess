# ♟️ Grandmaster Chess Engine & GUI

**A fully-featured chess game in Python/Pygame — custom move-generation engine, a built-in Negamax AI with alpha-beta pruning, and full Stockfish integration.**

## 📸 Screenshots

<div align="center">
  <img src="Chess/Screenshots/Screenshot 2026-03-07 111857.png" alt="Screenshot 1" width="30%">
  <img src="Chess/Screenshots/Screenshot 2026-03-07 111944.png" alt="Screenshot 2" width="30%">
  <img src="Chess/Screenshots/Screenshot 2026-03-07 112151.png" alt="Screenshot 3" width="30%">
</div>

## ✨ Key Features

- **Complete rules:** castling, en passant, and pawn promotion
- **Game modes:** Player vs Player, and Player vs AI as White or Black
- **Two AI opponents:** the built-in Negamax engine (alpha-beta pruning, MVV-LVA move ordering) or the Stockfish engine via UCI
- **Professional UI:** drag-and-drop pieces, valid-move highlighting, main menu
- **Chess clocks:** 3-minute Blitz, 5-minute, and 10-minute timers
- **PGN export:** save match history in standard Portable Game Notation
- **Move log:** algebraic notation panel, including `+` for check and `#` for checkmate
- **Audio:** sound effects for captures, checks, castling, promotions, game end, and illegal moves
- **Tools:** Undo, Restart, and AI move hints

## 🛠️ Tech Stack

- **Python 3.x** + **Pygame** for the GUI
- **Custom chess engine** for move generation and validation
- **Stockfish** (Python package + engine executable) as the top-strength opponent

## 🚀 Installation & Run

```bash
# 1. Clone the repository
git clone https://github.com/7efnawi/Grandmaster-Chess.git
cd Grandmaster-Chess

# 2. Install the Python packages
pip install pygame stockfish

# 3. Download the Stockfish executable from https://stockfishchess.org/
#    and place it in a folder named stockfish_engine/ in the project root

# 4. Run the game
python Chess/ChessMain.py
```

> Note: sound files belong in a `sounds/` directory and piece images in an `images/` directory.

## 🏗️ Architecture

Strict separation of concerns across three modules:

- **`ChessMain.py`** — GUI rendering, Pygame event loop, audio, timers, user interaction
- **`ChessEngine.py`** — game state, move validation, move logs, algebraic notation
- **`ChessAI.py`** — evaluation function, MVV-LVA move ordering, alpha-beta search, Stockfish UCI bridge

## 🎮 Controls

- **Mouse:** drag and drop pieces to move
- **UI buttons:** Undo, Hint, Export PGN, Restart
- **Z key:** undo shortcut
