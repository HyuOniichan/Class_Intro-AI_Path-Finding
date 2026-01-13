import numpy as np
import heapq
from maze import Maze

NUM_ROW = 30
NUM_COL = 47
START_POS = (1, 1)
END_POS = (NUM_ROW-2, NUM_COL-2)

new_maze = Maze(NUM_ROW, NUM_COL, START_POS, END_POS)
new_maze.generate_maze(0.3)


def dijkstra(maze, start_pos, end_pos):
    # Params
    directions = [(1,0), (0,1), (-1,0), (0,-1)]
    queue = []
    trace = {}
    
    # Init weight from start_pos to (x,y) pos
    dist = np.full(
        shape=maze.shape,
        fill_value=np.inf
    )
    
    sx, sy = start_pos
    dist[sx, sy] = 0
    trace[start_pos] = (-1, -1)
    
    # Use priority queue, sort by dist
    heapq.heappush(queue, (0, sx, sy))

    while len(queue) > 0:
        cur_dist, cur_x, cur_y = heapq.heappop(queue)
        
        if (cur_x, cur_y) == end_pos:
            break
        
        for i in range(4):
            dir_x, dir_y = directions[i]

            new_x = cur_x + dir_x
            new_y = cur_y + dir_y

            new_dist = cur_dist + maze[new_x, new_y]

            if (
                0 <= new_x < maze.shape[0] and
                0 <= new_y < maze.shape[1] and
                maze[new_x, new_y] != 0 and
                new_dist < dist[new_x, new_y]
            ):
                dist[new_x, new_y] = new_dist
                trace[(new_x, new_y)] = (cur_x, cur_y)
                heapq.heappush(queue, (new_dist, new_x, new_y))

    # Trace back
    path = []
    trace_pos = end_pos
    
    if end_pos not in trace:
        return path

    while trace_pos != (-1,-1):
        path.append(trace_pos)
        trace_pos = trace[trace_pos]
    
    path.reverse()
    
    return path




dijkstra_path, dijkstra_performance, dijkstra_std = new_maze.measure_performance(
    dijkstra,
    new_maze.maze, START_POS, END_POS,
    repeat=1000
)

print(dijkstra_path)

new_maze.display_better_maze(path=dijkstra_path)

print(dijkstra_performance)
print(dijkstra_std)


# 0.004918405199998233
# 0.002346478627895807
