# Grandmaster Chess Engine & GUI

## ♟️ Overview
A fully-featured, Python-based Chess Game built with Pygame. It features a custom chess engine for move generation and validation, a built-in Negamax AI with Alpha-Beta pruning, and full integration with the world-class **Stockfish** engine.

## 📸 Screenshots
<div align="center">
  <img src="Chess/Screenshots/Screenshot 2026-03-07 111857.png" alt="Screenshot 1" width="30%">
  <img src="Chess/Screenshots/Screenshot 2026-03-07 111944.png" alt="Screenshot 2" width="30%">
  <img src="Chess/Screenshots/Screenshot 2026-03-07 112151.png" alt="Screenshot 3" width="30%">
</div>

## ✨ Key Features
* **Advanced Gameplay:** Full support for castling, en passant, and pawn promotion.
* **Professional UI/UX:** Drag-and-drop piece movement, valid move highlighting, and a sleek centered Main Menu.
* **Game Modes:** Player vs Player (PvP) and Player vs AI (Play as White or Black).
* **Ultimate AI Opponent:** Play against a built-in AI or the formidable Stockfish engine.
* **Chess Clocks:** Built-in timers (e.g., 3-minute Blitz, 5-minute, 10-minute) for competitive play.
* **PGN Export:** Save your match history in standard Portable Game Notation (.pgn) format to analyze later.
* **Audio System:** Immersive sound effects for captures, checks, castling, promotions, game end, and illegal moves.
* **Interactive Tools:** On-screen buttons for Undo Move, Restart Game, and AI Move Hints.
* **Algebraic Notation:** Move log panel with standard chess notation (including '+' for check and '#' for checkmate).

## 🛠️ Prerequisites
To run this project, you need:
* Python 3.x
* Pygame library (`pip install pygame`)
* Stockfish Python library (`pip install stockfish`)
* Stockfish Executable: Download from [stockfishchess.org](https://stockfishchess.org/) and place the executable in a folder named `stockfish_engine/` within the project root.

## 🚀 Installation & Setup
1. Clone the repository or download the source code.
2. Install the required Python packages:
   `pip install pygame stockfish`
3. Add your sound files (.mp3 or .wav) to a `sounds/` directory.
4. Add your piece images to an `images/` directory.
5. Run the game:
   `python Chess/ChessMain.py`

## 🏗️ Clean Architecture (Project Structure)
The project strictly follows the Separation of Concerns principle:
* **`ChessMain.py`**: Handles all GUI rendering, Pygame event loops, audio playback, timers, and user interactions.
* **`ChessEngine.py`**: The brain of the chess rules. It manages the game state, validates moves, generates move logs, and handles advanced algebraic notation.
* **`ChessAI.py`**: The artificial intelligence module. It contains the evaluation function, Move Ordering (MVV-LVA), the Alpha-Beta pruning algorithm, and the Stockfish UCI bridge.

## 🎮 Controls
* **Mouse:** Drag and drop pieces to make a move.
* **UI Buttons:** Click the on-screen buttons to Undo, get a Hint, export PGN, or Restart.
* **Z Key:** Alternative shortcut to undo a move.
