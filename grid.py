import random
from dataclasses import dataclass
from typing import Tuple, List

@dataclass
class Cell:
    row: int
    
    col: int
    is_wall: bool = False
    is_visited: bool = False
    is_frontier: bool = False
    is_path: bool = False
    g_cost: float = float('inf')
    h_cost: float = 0
    f_cost: float = float('inf')
    parent: 'Cell' = None
    
    def reset(self):
        self.is_visited = False
        self.is_frontier = False
        self.is_path = False
        self.g_cost = float('inf')
        self.h_cost = 0
        self.f_cost = float('inf')
        self.parent = None

class Grid:
    def __init__(self, rows: int, cols: int):
        self.rows = rows
        self.cols = cols
        self.grid: List[List[Cell]] = []
        self.start: Tuple[int, int] = (1, 1)
        self.goal: Tuple[int, int] = (rows - 2, cols - 2)
        
        for i in range(rows):
            row = []
            for j in range(cols):
                row.append(Cell(i, j))
            self.grid.append(row)
    
    def generate_maze(self, obstacle_density: int = 30):
        self.reset()
        for i in range(1, self.rows - 1):
            for j in range(1, self.cols - 1):
                if random.randint(0, 100) < obstacle_density:
                    self.grid[i][j].is_wall = True
        self.grid[self.start[0]][self.start[1]].is_wall = False
        self.grid[self.goal[0]][self.goal[1]].is_wall = False
    
    def get_neighbors(self, row: int, col: int, diagonal: bool = False) -> List[Cell]:
        neighbors = []
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        if diagonal:
            directions.extend([(1, 1), (1, -1), (-1, 1), (-1, -1)])
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < self.rows and 0 <= new_col < self.cols:
                cell = self.grid[new_row][new_col]
                if not cell.is_wall:
                    neighbors.append(cell)
        return neighbors
    
    def reset(self):
        for row in self.grid:
            for cell in row:
                cell.reset()
    
    def reconstruct_path(self, cell: Cell) -> List[Tuple[int, int]]:
        path = []
        current = cell
        while current is not None:
            path.append((current.row, current.col))
            current = current.parent
        path.reverse()
        return path
    
    def mark_path(self, path: List[Tuple[int, int]]):
        for row, col in path:
            self.grid[row][col].is_path = True