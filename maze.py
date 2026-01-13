import random
import time
import numpy as np

class Maze:
    def __init__(self, num_row, num_col, start_pos, end_pos):
        self.num_row = num_row
        self.num_col = num_col
        self.start_pos = start_pos
        self.end_pos = end_pos
        
        # Init maze with full walls
        self.maze = np.zeros(
            shape=(num_row, num_col), 
            dtype=int
        )
        
        # Path types
        self.types = {
            'path': 1,
            'sand': 3,
            'water': 5,
            'mud': 10,
            'lava': 20,
        }
    
    def is_valid(self, position):
        """
        Check if a position is valid
        
        :param num_row: Number of rows
        :param num_col: Number of columns
        :param position: Current position, shape (2,)
        """
        
        x, y = position
        
        return (0 < x < self.num_row-1) and (0 < y < self.num_col-1)

    def random_weight(self, types=[]):
        """
        Return specific weight for each type.
        If type is not indicated, generate random weight.
        
        :param type: Possible types:
        - road = 0.5 (optional)
        - path = 1
        - sand = 3
        - water = 5
        - mud = 10
        - lava = 20
        """
        
        num_type = len(types)
        
        if num_type == 0:
            return 1
        
        # [0, num_type-1]
        rand_type_idx = int(np.floor(random.random() * num_type))
        rand_type = types[rand_type_idx]

        return self.types[rand_type]

    # recursive dfs
    def dig(self, current_position, path_types=['path']):
        """
        Recursive DFS
        
        :param current_position: Current position, shape (2,)
        """
        
        # Mark current position as path
        cur_x, cur_y = current_position
        
        # If it already digged
        if self.maze[cur_x, cur_y] != 0:
            return
        
        self.maze[cur_x, cur_y] = self.random_weight(['path'])
        
        # Choose a random direction to dig
        directions = [(2,0), (0,2), (-2,0), (0,-2)]
        random.shuffle(directions)

        for direction in directions:
            dir_x, dir_y = direction

            new_x = cur_x + dir_x
            new_y = cur_y + dir_y
            
            if not self.is_valid((new_x, new_y)):
                continue
            
            # If new position hasn't been checked yet (still a wall)
            if self.maze[new_x, new_y] == 0:
                # Digging middle blocks
                self.maze[cur_x + dir_x // 2, cur_y + dir_y // 2] = self.random_weight(path_types)
                
                # Continue digging
                self.dig((new_x, new_y))
    
    def random_dig(self, probability=0.0, path_types=['path']):
        directions = [(1,0), (0,1), (-1,0), (0,-1)]
        
        for x in range(1, self.num_row-1):
            for y in range(1, self.num_col-1):
                if self.maze[x, y] == 0:
                    # Check if break this wall connect 2 paths
                    neighbors = np.sum(
                        np.array([
                            self.maze[x+dx, y+dy] for dx, dy in directions
                        ]) > 0
                    )
                    
                    # Gacha
                    if neighbors >= 2 and random.random() < probability:
                        self.maze[x, y] = self.random_weight(path_types)
                    
            
    # Generate maze
    def generate_maze(self, probability=0.0, path_types=['path']):
        if not self.is_valid(self.start_pos):
            self.start_pos = (0, 0)
            
        if not self.is_valid(self.end_pos):
            self.end_pos = (self.num_row-1, self.num_col-1)
        
        # Create path
        self.dig(self.start_pos, path_types)
        
        # Open end position
        ex, ey = self.end_pos
        self.maze[ex, ey] = 1
        
        # Break random walls to create multiple path
        self.random_dig(probability, path_types)
        
        return self.maze

    def display_maze(self):
        for i in range(self.num_row):
            for j in range(self.num_col):
                if self.maze[i, j] == 0:
                    print('#', end='')
                else:
                    print(' ', end='')
            print()
    
    def display_better_maze(self, path=[]):
        for i in range(self.num_row):
            for j in range(self.num_col):
                if self.maze[i, j] == 0:
                    type = ''
                    
                    if (
                        (j-1 >= 0 and self.maze[i, j-1] == 0) or 
                        (j+1 < self.num_col and self.maze[i, j+1] == 0)
                    ):
                        type = 'row'
                    
                    if (
                        (i-1 >= 0 and self.maze[i-1, j] == 0) or 
                        (i+1 < self.num_row and self.maze[i+1, j] == 0)
                    ):
                        if type == 'row':
                            type = 'both'
                        else: 
                            type = 'col'
                    
                    if type == 'col':
                        print('|', end='')
                    elif type == 'row':
                        print('-', end='')
                    else:
                        print('+', end='')
                elif (i, j) in path:
                    if (i, j) == self.start_pos:
                        print('s', end='')
                    elif (i, j) == self.end_pos:
                        print('e', end='')
                    else:
                        print('o', end='')
                else:
                    if self.maze[i, j] == self.types['path']:
                        print(' ', end='')
                    elif self.maze[i, j] == self.types['sand']:
                        print('s', end='')
                    elif self.maze[i, j] == self.types['water']:
                        print('w', end='')
                    elif self.maze[i, j] == self.types['mud']:
                        print('m', end='')
                    elif self.maze[i, j] == self.types['lava']:
                        print('l', end='')
                    else:
                        print('?', end='')
            print()
    
    def compute_cost(self, path):
        prev_x, prev_y = self.start_pos
        cost = self.maze[prev_x, prev_y]
        
        for i in range(1, len(path)):
            cur_x, cur_y = path[i]
            cost += self.maze[cur_x, cur_y]
        
        return cost

    def measure_performance(self, algorithm, *args, repeat=1):
        """
        Measure excecution time of a specific algorithm.
        
        :param algorithm: Algorithm
        :param args: Algorithm's arguments
        :param repeat: Times repeat algorithm
        """
        
        start_time = time.perf_counter()
        
        times = []
        
        prev_time = start_time

        result = None
        
        for _ in range(repeat):
            result = algorithm(*args)

            minor_time = time.perf_counter() - prev_time
            times.append(minor_time)

            prev_time = time.perf_counter()
        
        standard_deviation = np.std(times)
        
        end_time = time.perf_counter()
        
        avg_time = (end_time - start_time) / repeat

        return result, avg_time, standard_deviation
