from maze import Maze

NUM_ROW = 30
NUM_COL = 47
START_POS = (1, 1)
END_POS = (NUM_ROW-2, NUM_COL-2)

new_maze = Maze(NUM_ROW, NUM_COL, START_POS, END_POS)
new_maze.generate_maze(probability=0.3)


def dfs(maze, start_pos, end_pos):
    directions = [(1,0), (0,1), (-1,0), (0,-1)]
    
    stack = []
    visited = []
    trace = {}
    
    stack.append(start_pos)
    visited.append(start_pos)
    trace[start_pos] = (-1, -1)

    while len(stack) > 0:
        if trace.get(end_pos, -1) != -1:
            break
        
        cur_x, cur_y = stack.pop()
        
        for i in range(4):
            dir_x, dir_y = directions[i]

            new_x = cur_x + dir_x
            new_y = cur_y + dir_y
            
            new_pos = (new_x, new_y)

            if new_pos == end_pos:
                trace[end_pos] = (cur_x, cur_y)
                break
            
            if (
                0 <= new_x < NUM_ROW and
                0 <= new_y < NUM_COL and
                maze[new_x, new_y] == 1 and
                new_pos not in visited
            ):
                stack.append(new_pos)
                visited.append(new_pos)
                trace[new_pos] = (cur_x, cur_y)
    
    path = []
    trace_pos = end_pos
    
    if end_pos not in trace:
        return path
    
    while trace[trace_pos] != (-1, -1):
        path.append(trace_pos)
        trace_pos = trace[trace_pos]
    
    path.append(start_pos)
    path.reverse()
    
    return path



dfs_path, dfs_performance, dfs_std = new_maze.measure_performance(
    dfs,
    new_maze.maze, START_POS, END_POS,
    repeat=1000
)

print(dfs_path)

new_maze.display_better_maze(path=dfs_path)

print(dfs_performance)
print(dfs_std)

# 0.009032690599997294
# 0.0023775587641659134
