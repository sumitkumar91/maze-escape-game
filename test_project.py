from project import generate_maze, solve_bfs, move

def test_generate_maze_dimensions():
    maze = generate_maze(21, 21)
    assert len(maze) == 21
    assert len(maze[0]) == 21

def test_generate_maze_start_end_open():
    maze = generate_maze(11, 11)
    assert maze[1][1] == 0
    assert maze[9][9] == 0

def test_generate_maze_borders_are_walls():
    maze = generate_maze(11, 11)
    for c in range(11):
        assert maze[0][c] == 1
        assert maze[10][c] == 1
    for r in range(11):
        assert maze[r][0] == 1
        assert maze[r][10] == 1

def test_solve_bfs_returns_path():
    maze = generate_maze(11, 11)
    path = solve_bfs(maze)
    assert len(path) > 0
    assert path[0] == (1, 1)
    assert path[-1] == (9, 9)

def test_solve_bfs_path_is_valid():
    maze = generate_maze(11, 11)
    path = solve_bfs(maze)
    for r, c in path:
        assert maze[r][c] == 0

def test_solve_bfs_path_is_connected():
    maze = generate_maze(11, 11)
    path = solve_bfs(maze)
    for i in range(len(path) - 1):
        r1, c1 = path[i]
        r2, c2 = path[i + 1]
        assert abs(r1 - r2) + abs(c1 - c2) == 1

def test_move_into_wall():
    maze = [
        [1, 1, 1],
        [1, 0, 0],
        [1, 1, 1],
    ]
    assert move(maze, (1, 1), (-1, 0)) == (1, 1)
    assert move(maze, (1, 1), (1, 0)) == (1, 1)
    assert move(maze, (1, 1), (0, -1)) == (1, 1)

def test_move_valid():
    maze = [
        [1, 1, 1],
        [1, 0, 0],
        [1, 1, 1],
    ]
    assert move(maze, (1, 1), (0, 1)) == (1, 2)

def test_move_out_of_bounds():
    maze = [[0, 0], [0, 0]]
    assert move(maze, (0, 0), (-1, 0)) == (0, 0)
