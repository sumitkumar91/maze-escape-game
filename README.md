# Maze Escape

> CS50's Introduction to Programming with Python - Final Project

**Video Demo:** https://youtu.be/WQN2ySaNxXo?si=hV1JmOODjeHGVsaH

A terminal-based maze game where you navigate through a randomly generated maze and race to the exit. Every run generates a unique maze. BFS-powered solve feature shows the shortest path when you're stuck.

---

## Features

- Random maze generation using recursive backtracking
- 3 difficulty levels: Easy (21×21), Medium (31×31), Hard (41×41)
- Real-time movement with arrow keys or WASD
- Live timer
- Press Space to reveal the shortest path to the exit (BFS)
- Colorful terminal display using Python's built-in `curses`

---

## How It Works

### Maze Generation: Recursive Backtracking
The maze is built using an iterative version of the recursive backtracking algorithm. It starts from cell (1,1) and maintains a stack of visited cells. At each step it picks a random unvisited neighbor two cells away, carves a passage through the wall between them, and pushes the neighbor onto the stack. When no unvisited neighbors remain, it backtracks by popping the stack. Because directions are shuffled randomly at every step, each generated maze is completely unique.

### Solve Feature: Breadth-First Search (BFS)
When you press Space, the game runs BFS from your current position to the exit. BFS explores all cells one step away before moving to cells two steps away, and so on, which guarantees the first time it reaches the exit, it has found the shortest possible path. The path is highlighted in yellow on the maze. Unlike DFS, which can wander down long dead ends, BFS always gives you the most direct route.

---

## How to Play

```bash
python project.py
```

| Key | Action |
|-----|--------|
| Arrow keys / WASD | Move |
| Space | Toggle solve path |
| Q | Quit |

---

## Project Structure

```
maze-escape-game/
├── project.py        # Game logic
├── test_project.py   # Pytest tests
└── requirements.txt  # No external dependencies
```

---

## Running Tests

```bash
pytest test_project.py -v
```

---

## Requirements

No external libraries required. Uses Python standard library only (`curses`, `collections`, `random`, `time`).
