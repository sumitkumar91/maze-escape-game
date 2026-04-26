import curses
import time
import random
from collections import deque

WALL = 1
PATH = 0

def main():
    print("╔══════════════════╗")
    print("║   MAZE ESCAPE    ║")
    print("╚══════════════════╝")
    print("\nDifficulty:")
    print("  1. Easy   (21x21)")
    print("  2. Medium (31x31)")
    print("  3. Hard   (41x41)")
    choice = input("\nChoose (1-3): ").strip()
    sizes = {"1": (21, 21), "2": (31, 31), "3": (41, 41)}
    height, width = sizes.get(choice, (21, 21))
    maze = generate_maze(width, height)
    curses.wrapper(lambda stdscr: game_loop(stdscr, maze))

def generate_maze(width, height):
    if width % 2 == 0:
        width += 1
    if height % 2 == 0:
        height += 1

    maze = [[WALL] * width for _ in range(height)]
    maze[1][1] = PATH

    stack = [(1, 1)]
    while stack:
        r, c = stack[-1]
        directions = [(0, 2), (2, 0), (0, -2), (-2, 0)]
        random.shuffle(directions)
        moved = False
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 < nr < height - 1 and 0 < nc < width - 1 and maze[nr][nc] == WALL:
                maze[r + dr // 2][c + dc // 2] = PATH
                maze[nr][nc] = PATH
                stack.append((nr, nc))
                moved = True
                break
        if not moved:
            stack.pop()

    maze[height - 2][width - 2] = PATH
    return maze

def solve_bfs(maze, start=(1, 1)):
    height = len(maze)
    width = len(maze[0])
    end = (height - 2, width - 2)

    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        (r, c), path = queue.popleft()
        if (r, c) == end:
            return path
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < height and 0 <= nc < width and maze[nr][nc] == PATH and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append(((nr, nc), path + [(nr, nc)]))
    return []

def move(maze, pos, direction):
    r, c = pos
    dr, dc = direction
    nr, nc = r + dr, c + dc
    if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]) and maze[nr][nc] == PATH:
        return (nr, nc)
    return pos

def game_loop(stdscr, maze):
    curses.curs_set(0)
    stdscr.nodelay(True)
    curses.start_color()
    curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_YELLOW, curses.COLOR_BLACK)
    curses.init_pair(3, curses.COLOR_RED, curses.COLOR_BLACK)
    curses.init_pair(4, curses.COLOR_WHITE, curses.COLOR_BLACK)
    curses.init_pair(5, curses.COLOR_CYAN, curses.COLOR_BLACK)

    height = len(maze)
    width = len(maze[0])
    player = (1, 1)
    end = (height - 2, width - 2)
    solve_path = set()
    showing_solve = False
    start_time = time.time()
    final_time = None
    won = False

    KEY_MAP = {
        curses.KEY_UP: (-1, 0),
        curses.KEY_DOWN: (1, 0),
        curses.KEY_LEFT: (0, -1),
        curses.KEY_RIGHT: (0, 1),
        ord("w"): (-1, 0),
        ord("s"): (1, 0),
        ord("a"): (0, -1),
        ord("d"): (0, 1),
    }

    while True:
        elapsed = final_time if won else time.time() - start_time
        stdscr.clear()

        hud = f" Time: {elapsed:.1f}s | WASD/Arrows: move | Space: solve | Q: quit "
        try:
            stdscr.addstr(0, 0, hud, curses.color_pair(5))
        except curses.error:
            pass

        for r in range(height):
            for c in range(width):
                y, x = r + 1, c
                try:
                    if (r, c) == player:
                        stdscr.addstr(y, x, "●", curses.color_pair(1) | curses.A_BOLD)
                    elif (r, c) == end:
                        stdscr.addstr(y, x, "E", curses.color_pair(3) | curses.A_BOLD)
                    elif showing_solve and (r, c) in solve_path:
                        stdscr.addstr(y, x, "·", curses.color_pair(2))
                    elif maze[r][c] == WALL:
                        stdscr.addstr(y, x, "█", curses.color_pair(4))
                    else:
                        stdscr.addstr(y, x, " ")
                except curses.error:
                    pass

        if won:
            msg = f" You escaped in {elapsed:.1f}s! Press Q to quit. "
            try:
                stdscr.addstr(height + 2, 0, msg, curses.color_pair(1) | curses.A_BOLD)
            except curses.error:
                pass

        stdscr.refresh()

        key = stdscr.getch()
        if key in (ord("q"), ord("Q")):
            break

        if not won:
            if key == ord(" "):
                solve_path = set(solve_bfs(maze, start=player))
                showing_solve = not showing_solve
            elif key in KEY_MAP:
                player = move(maze, player, KEY_MAP[key])
                showing_solve = False
                if player == end:
                    won = True
                    final_time = time.time() - start_time

        time.sleep(0.05)

if __name__ == "__main__":
    main()
