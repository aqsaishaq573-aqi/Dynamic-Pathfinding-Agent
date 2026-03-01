import heapq
from typing import List, Tuple, Callable
from grid import Grid, Cell

class AStar:
    """
    A* Search Algorithm
    
    f(n) = g(n) + h(n)
    where:
    - g(n) = cost from start to node n
    - h(n) = heuristic estimated cost from n to goal
    
    Properties:
    - Complete: Yes (guaranteed to find solution if one exists)
    - Optimal: Yes (if heuristic is admissible)
    - Time Complexity: O(b^d) in worst case
    - Space Complexity: O(b^d)
    
    where b = branching factor, d = depth of solution
    """
    
    def __init__(self, grid: Grid, heuristic: Callable):
        self.grid = grid
        self.heuristic = heuristic
        self.open_set = []  # Priority queue (min-heap)
        self.closed_set = set()
        self.nodes_expanded = 0
    
    def search(self) -> List[Tuple[int, int]]:
        """Execute A* search"""
        self.grid.reset()
        self.open_set = []
        self.closed_set = set()
        self.nodes_expanded = 0
        
        start_cell = self.grid.grid[self.grid.start[0]][self.grid.start[1]]
        goal_cell = self.grid.grid[self.grid.goal[0]][self.grid.goal[1]]
        
        # Initialize start cell
        start_cell.g_cost = 0
        start_cell.h_cost = self.heuristic(self.grid.start, self.grid.goal)
        start_cell.f_cost = start_cell.h_cost
        
        # Add start to open set
        heapq.heappush(self.open_set, (start_cell.f_cost, id(start_cell), start_cell))
        start_cell.is_frontier = True
        
        while self.open_set:
            _, _, current = heapq.heappop(self.open_set)
            
            if (current.row, current.col) in self.closed_set:
                continue
            
            current.is_frontier = False
            current.is_visited = True
            self.closed_set.add((current.row, current.col))
            self.nodes_expanded += 1
            
            # Goal reached
            if (current.row, current.col) == self.grid.goal:
                path = self.grid.reconstruct_path(current)
                self.grid.mark_path(path)
                return path
            
            # Explore neighbors
            neighbors = self.grid.get_neighbors(current.row, current.col)
            
            for neighbor in neighbors:
                if (neighbor.row, neighbor.col) in self.closed_set:
                    continue
                
                # Calculate costs
                new_g_cost = current.g_cost + 1
                
                # Skip if we've found a better path to this neighbor
                if new_g_cost >= neighbor.g_cost:
                    continue
                
                # Update neighbor
                neighbor.parent = current
                neighbor.g_cost = new_g_cost
                neighbor.h_cost = self.heuristic((neighbor.row, neighbor.col), self.grid.goal)
                neighbor.f_cost = neighbor.g_cost + neighbor.h_cost
                neighbor.is_frontier = True
                
                heapq.heappush(self.open_set, (neighbor.f_cost, id(neighbor), neighbor))
        
        return []  # No path found


class GreedyBestFirstSearch:
    """
    Greedy Best-First Search Algorithm
    
    f(n) = h(n)
    Uses only the heuristic evaluation, ignoring path cost
    
    Properties:
    - Complete: No (may fail to find solution even if one exists)
    - Optimal: No (doesn't guarantee optimal path)
    - Time Complexity: O(b^m) in worst case
    - Space Complexity: O(b^m)
    - Faster than A* but less reliable
    
    where b = branching factor, m = maximum depth
    
    Use when: Speed is more important than optimality, or
    when you need a quick approximation
    """
    
    def __init__(self, grid: Grid, heuristic: Callable):
        self.grid = grid
        self.heuristic = heuristic
        self.open_set = []  # Priority queue (min-heap)
        self.closed_set = set()
        self.nodes_expanded = 0
    
    def search(self) -> List[Tuple[int, int]]:
        """Execute Greedy Best-First search"""
        self.grid.reset()
        self.open_set = []
        self.closed_set = set()
        self.nodes_expanded = 0
        
        start_cell = self.grid.grid[self.grid.start[0]][self.grid.start[1]]
        
        # Initialize start cell
        start_cell.h_cost = self.heuristic(self.grid.start, self.grid.goal)
        
        # Add start to open set
        heapq.heappush(self.open_set, (start_cell.h_cost, id(start_cell), start_cell))
        start_cell.is_frontier = True
        
        while self.open_set:
            _, _, current = heapq.heappop(self.open_set)
            
            if (current.row, current.col) in self.closed_set:
                continue
            
            current.is_frontier = False
            current.is_visited = True
            self.closed_set.add((current.row, current.col))
            self.nodes_expanded += 1
            
            # Goal reached
            if (current.row, current.col) == self.grid.goal:
                path = self.grid.reconstruct_path(current)
                self.grid.mark_path(path)
                return path
            
            # Explore neighbors
            neighbors = self.grid.get_neighbors(current.row, current.col)
            
            for neighbor in neighbors:
                if (neighbor.row, neighbor.col) in self.closed_set:
                    continue
                
                # Only use heuristic (no g_cost)
                neighbor.h_cost = self.heuristic((neighbor.row, neighbor.col), self.grid.goal)
                
                # Only add if not already in open set
                if neighbor not in [item[2] for item in self.open_set]:
                    neighbor.parent = current
                    neighbor.is_frontier = True
                    heapq.heappush(self.open_set, (neighbor.h_cost, id(neighbor), neighbor))
        
        return []  # No path found


class BreadthFirstSearch:
    """
    Breadth-First Search (BFS)
    Uninformed search algorithm for comparison
    
    Properties:
    - Complete: Yes
    - Optimal: Yes (for unweighted graphs)
    - Time Complexity: O(V + E)
    - Space Complexity: O(V)
    """
    
    def __init__(self, grid: Grid):
        self.grid = grid
        self.open_set = []  # Queue
        self.closed_set = set()
        self.nodes_expanded = 0
    
    def search(self) -> List[Tuple[int, int]]:
        """Execute BFS search"""
        self.grid.reset()
        self.open_set = [self.grid.grid[self.grid.start[0]][self.grid.start[1]]]
        self.closed_set = set()
        self.nodes_expanded = 0
        
        while self.open_set:
            current = self.open_set.pop(0)
            
            if (current.row, current.col) in self.closed_set:
                continue
            
            current.is_visited = True
            self.closed_set.add((current.row, current.col))
            self.nodes_expanded += 1
            
            # Goal reached
            if (current.row, current.col) == self.grid.goal:
                path = self.grid.reconstruct_path(current)
                self.grid.mark_path(path)
                return path
            
            # Explore neighbors
            neighbors = self.grid.get_neighbors(current.row, current.col)
            
            for neighbor in neighbors:
                if (neighbor.row, neighbor.col) not in self.closed_set:
                    neighbor.parent = current
                    neighbor.is_frontier = True
                    self.open_set.append(neighbor)
        
        return []  # No path found