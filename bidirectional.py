from collections import deque

from maze import Maze

NUM_ROW = 30
NUM_COL = 47
START_POS = (1, 1)
END_POS = (NUM_ROW-2, NUM_COL-2)

new_maze = Maze(NUM_ROW, NUM_COL, START_POS, END_POS)
new_maze.generate_maze(probability=0.3)


def bidirectional(maze, start, end):
    rows, cols = maze.shape
    directions = [(1,0), (0,1), (-1,0), (0,-1)]

    q_start = deque([start])
    q_end = deque([end])

    visited_start = {start}
    visited_end = {end}

    parent_start = {start: None}
    parent_end = {end: None}

    meet = None

    while q_start and q_end:
        # Expand from start side
        for _ in range(len(q_start)):
            x, y = q_start.popleft()

            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if (
                    0 <= nx < rows and
                    0 <= ny < cols and
                    maze[nx, ny] == 0 and
                    (nx, ny) not in visited_start
                ):
                    parent_start[(nx, ny)] = (x, y)
                    visited_start.add((nx, ny))
                    q_start.append((nx, ny))

                    if (nx, ny) in visited_end:
                        meet = (nx, ny)
                        break
            if meet:
                break

        if meet:
            break

        # Expand from end side
        for _ in range(len(q_end)):
            x, y = q_end.popleft()

            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if (
                    0 <= nx < rows and
                    0 <= ny < cols and
                    maze[nx, ny] == 0 and
                    (nx, ny) not in visited_end
                ):
                    parent_end[(nx, ny)] = (x, y)
                    visited_end.add((nx, ny))
                    q_end.append((nx, ny))

                    if (nx, ny) in visited_start:
                        meet = (nx, ny)
                        break
            if meet:
                break

    if meet is None:
        return []

    # Reconstruct path
    path = []

    cur = meet
    while cur is not None:
        path.append(cur)
        cur = parent_start[cur]
    path.reverse()

    cur = parent_end[meet]
    while cur is not None:
        path.append(cur)
        cur = parent_end[cur]

    return path


bidir_path, bidir_performance, bidir_std = new_maze.measure_performance(
    bidirectional,
    new_maze.maze, START_POS, END_POS,
    repeat=1000
)

print(bidir_path)

new_maze.display_better_maze(path=bidir_path)

print(bidir_performance)
print(bidir_std)

# 0.0005233618999991449
# 0.0003697267714839596
