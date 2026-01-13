# A 2D grid
# Each position have a value
# 0 for free, 1 for wall, 

from maze import Maze

NUM_ROW = 30
NUM_COL = 47
START_POS = (1, 1)
END_POS = (NUM_ROW-2, NUM_COL-2)

new_maze = Maze(NUM_ROW, NUM_COL, START_POS, END_POS)
new_maze.generate_maze(probability=0.3)


def bfs(maze, start_pos, end_pos):
    directions = [(1,0), (0,1), (-1,0), (0,-1)]
    
    queue = []
    visited = []
    trace = {}
    
    queue.append(start_pos)
    visited.append(start_pos)
    trace[start_pos] = (-1,-1)
    
    while len(queue) > 0:
        # If path found -> break
        if trace.get(end_pos, -1) != -1:
            break
        
        cur_x, cur_y = queue.pop(0)
        
        for i in range(4):
            dir_x, dir_y = directions[i]

            new_x = cur_x + dir_x
            new_y = cur_y + dir_y
            
            # Reach the end
            if (new_x, new_y) == end_pos:
                trace[(new_x, new_y)] = (cur_x, cur_y)
                break
                 
            # Check if new pos is valid and not visited yet
            if (
                (0 <= new_x < NUM_ROW) 
                and (0 <= new_y < NUM_COL)
                and (maze[new_x, new_y] == 1)
                and ((new_x, new_y) not in visited)
            ):
                new_pos = (new_x, new_y)

                queue.append(new_pos)
                visited.append(new_pos)
                trace[new_pos] = (cur_x, cur_y)
    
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


# bfs_path = bfs(new_maze.maze, START_POS, END_POS)
# print(bfs_path)


bfs_path, bfs_performance, bfs_std = new_maze.measure_performance(
    bfs,
    new_maze.maze, START_POS, END_POS,
    repeat=1000
)

print(bfs_path)

new_maze.display_better_maze(path=bfs_path)

print(bfs_performance)
print(bfs_std)

# 0.012861469399998895
# 0.0037447123218744246
