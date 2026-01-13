import numpy as np
import heapq
from maze import Maze

NUM_ROW = 30
NUM_COL = 47
START_POS = (1, 1)
END_POS = (NUM_ROW-2, NUM_COL-2)

new_maze = Maze(NUM_ROW, NUM_COL, START_POS, END_POS)
new_maze.generate_maze(
    probability=0.3,
    path_types=['path']
)


def astar(maze, start_pos, end_pos):
    # Params
    directions = [(1,0), (0,1), (-1,0), (0,-1)]
    queue = []
    trace = {}
    
    # Init computing functions
    # h - Estimated distance from current position to end position
    # Since only 4 directions are allowed --> Use Manhattan distance
    h = np.zeros(shape=maze.shape)
    # g - Distance from start to current position (like dist[] in Dijkstra)
    g = np.zeros(shape=maze.shape)
    # f = g + h
    f = np.full(shape=maze.shape, fill_value=np.inf)
    
    # Init start values
    sx, sy = start_pos
    ex, ey = end_pos
    
    g[sx, sy], h[sx, sy] = 0, abs(ex - sx) + abs(ey - sy)
    f[sx, sy] = g[sx, sy] + h[sx, sy]
    
    trace[start_pos] = (-1, -1)
    
    # Priority queue, sort by f
    heapq.heappush(queue, (f[sx, sy], sx, sy))
    
    while len(queue) > 0:
        cur_f, cur_x, cur_y = heapq.heappop(queue)
        
        if (cur_x, cur_y) == end_pos:
            break
        
        # Skip outdated node
        if cur_f > f[cur_x, cur_y]:
            continue
        
        for i in range(4):
            dir_x, dir_y = directions[i]

            new_x = cur_x + dir_x
            new_y = cur_y + dir_y
            
            if (
                0 <= new_x < maze.shape[0] and
                0 <= new_y < maze.shape[1] and
                maze[new_x, new_y] != 0
            ):
                # Compute heuristic
                g[new_x, new_y] = g[cur_x, cur_y] + maze[new_x, new_y]
                h[new_x, new_y] = abs(ex - new_x) + abs(ey - new_y)
                
                new_f = g[new_x, new_y] + h[new_x, new_y]
                
                if new_f < f[new_x, new_y]:
                    f[new_x, new_y] = new_f
                    trace[(new_x, new_y)] = (cur_x, cur_y)
                    heapq.heappush(queue, (new_f, new_x, new_y))

    # Trace back
    path = []
    trace_pos = end_pos
    
    if end_pos not in trace:
        return path
    
    while trace_pos != (-1, -1):
        path.append(trace_pos)
        trace_pos = trace[trace_pos]
    
    path.reverse()
    
    return path



astar_path, astar_perf, astar_std = new_maze.measure_performance(
    astar,
    new_maze.maze, START_POS, END_POS,
    repeat=1000
)

astar_cost = new_maze.compute_cost(astar_path)

print(astar_path)

new_maze.display_better_maze()
new_maze.display_better_maze(path=astar_path)

print(f"Execute time: {astar_perf}")
print(f"Cost: {astar_cost}")
print(f"Standard Deviation: {astar_std}")

# Execute time: 0.00014930589999858057
# Standard Deviation: 8.043688535383299e-05
