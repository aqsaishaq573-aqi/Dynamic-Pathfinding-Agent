import random
import time
from typing import List, Tuple
from grid import Grid

class DynamicMode:
    """
    Dynamic Mode: Handles real-time obstacle spawning and path re-planning
    
    Features:
    - Spawns new obstacles with a small probability at each time step
    - Detects when obstacles block the current path
    - Re-plans path immediately when collision is detected
    - Optimized to avoid unnecessary full re-calculations
    """
    
    def __init__(self, grid: Grid, algorithm, spawn_probability: float = 0.05):
        self.grid = grid
        self.algorithm = algorithm
        self.spawn_probability = spawn_probability  # 5% chance per step
        self.path = []
        self.current_position = grid.start
        self.replans = 0
        self.obstacles_spawned = 0
    
    def search_with_dynamic_obstacles(self) -> List[Tuple[int, int]]:
        """
        Execute search with dynamic obstacles
        Agent moves along calculated path, replanning when necessary
        """
        # Calculate initial path
        self.path = self.algorithm.search()
        
        if not self.path:
            return []
        
        final_path = []
        
        # Follow path and handle dynamic obstacles
        for i, position in enumerate(self.path):
            self.current_position = position
            final_path.append(position)
            
            # Spawn random obstacles
            self._spawn_obstacles()
            
            # Check if path is still valid
            if not self._is_path_valid(self.path[i:]):
                # Replan from current position
                new_path = self._replan_from_current()
                
                if new_path:
                    # Add remaining path
                    final_path.extend(new_path[1:])  # Skip current position
                    break
                else:
                    # No path found, return what we have
                    break
        
        # Mark final path
        self.grid.mark_path(final_path)
        return final_path
    
    def _spawn_obstacles(self):
        """Randomly spawn new obstacles on the grid"""
        for i in range(self.grid.rows):
            for j in range(self.grid.cols):
                # Don't spawn on start or goal
                if (i, j) == self.grid.start or (i, j) == self.grid.goal:
                    continue
                
                # Only spawn on empty cells
                cell = self.grid.grid[i][j]
                if not cell.is_wall and random.random() < self.spawn_probability:
                    cell.is_wall = True
                    self.obstacles_spawned += 1
    
    def _is_path_valid(self, remaining_path: List[Tuple[int, int]]) -> bool:
        """Check if remaining path is still valid (no walls blocking it)"""
        if not remaining_path:
            return False
        
        for row, col in remaining_path:
            if self.grid.grid[row][col].is_wall:
                return False
        
        return True
    
    def _replan_from_current(self) -> List[Tuple[int, int]]:
        """Re-plan path from current position to goal"""
        # Temporarily set start to current position
        original_start = self.grid.start
        self.grid.start = self.current_position
        
        # Clear the grid visualization for re-planning
        for row in self.grid.grid:
            for cell in row:
                cell.is_visited = False
                cell.is_frontier = False
                cell.is_path = False
        
        # Search again from current position
        new_path = self.algorithm.search()
        
        # Restore original start
        self.grid.start = original_start
        
        if new_path:
            self.replans += 1
        
        return new_path
    
    def detect_collision(self, path: List[Tuple[int, int]]) -> bool:
        """Detect if any obstacle is on the current path"""
        for row, col in path:
            if self.grid.grid[row][col].is_wall:
                return True
        return False
    
    def get_statistics(self) -> dict:
        """Return statistics about dynamic search"""
        return {
            "replans": self.replans,
            "obstacles_spawned": self.obstacles_spawned,
            "path_length": len(self.path)
        }


class AdaptivePathfinder:
    """
    Advanced dynamic pathfinding with reactive re-planning
    Uses a window-based approach for continuous path adaptation
    """
    
    def __init__(self, grid: Grid, algorithm, window_size: int = 5):
        self.grid = grid
        self.algorithm = algorithm
        self.window_size = window_size  # Look-ahead window
        self.full_path = []
        self.current_index = 0
        self.replans = 0
    
    def search_adaptively(self) -> List[Tuple[int, int]]:
        """
        Execute adaptive search with look-ahead window
        Replans when obstacles enter the window
        """
        # Initial full path
        self.full_path = self.algorithm.search()
        
        if not self.full_path:
            return []
        
        executed_path = []
        self.current_index = 0
        
        while self.current_index < len(self.full_path):
            current_pos = self.full_path[self.current_index]
            executed_path.append(current_pos)
            
            # Get window of next positions
            window_end = min(self.current_index + self.window_size, len(self.full_path))
            window = self.full_path[self.current_index:window_end]
            
            # Check if any obstacles are in the window
            if self._obstacles_in_window(window):
                # Replan from current position
                new_path = self._replan_from_current()
                
                if new_path:
                    self.full_path[self.current_index:] = new_path
                    self.replans += 1
                else:
                    # No path found, stop
                    break
            
            self.current_index += 1
        
        return executed_path
    
    def _obstacles_in_window(self, window: List[Tuple[int, int]]) -> bool:
        """Check if any obstacles are in the look-ahead window"""
        for row, col in window[1:]:  # Skip current position
            if self.grid.grid[row][col].is_wall:
                return True
        return False
    
    def _replan_from_current(self) -> List[Tuple[int, int]]:
        """Re-plan from current position"""
        current_pos = self.full_path[self.current_index]
        original_start = self.grid.start
        self.grid.start = current_pos
        
        new_path = self.algorithm.search()
        self.grid.start = original_start
        
        return new_path