from typing import Tuple
import math

def manhattan(current: Tuple[int, int], goal: Tuple[int, int]) -> float:
    """
    Manhattan Distance heuristic
    Also known as taxicab or L1 distance
    Formula: |x1 - x2| + |y1 - y2|
    
    Suitable for: Grid-based movement with 4-connected neighbors
    Admissible: Yes (never overestimates for 4-connected grids)
    Consistency: Yes
    """
    return abs(current[0] - goal[0]) + abs(current[1] - goal[1])


def euclidean(current: Tuple[int, int], goal: Tuple[int, int]) -> float:
    """
    Euclidean Distance heuristic
    Also known as straight-line distance
    Formula: sqrt((x1 - x2)^2 + (y1 - y2)^2)
    
    Suitable for: Any grid-based movement
    Admissible: Yes
    Consistency: Yes
    """
    dx = current[0] - goal[0]
    dy = current[1] - goal[1]
    return math.sqrt(dx * dx + dy * dy)


def diagonal(current: Tuple[int, int], goal: Tuple[int, int]) -> float:
    """
    Chebyshev Distance heuristic (also called diagonal distance or max distance)
    Formula: max(|x1 - x2|, |y1 - y2|)
    
    Suitable for: Grid-based movement with 8-connected neighbors (allows diagonals)
    Admissible: Yes
    Consistency: Yes
    """
    dx = abs(current[0] - goal[0])
    dy = abs(current[1] - goal[1])
    return max(dx, dy)


def octile(current: Tuple[int, int], goal: Tuple[int, int]) -> float:
    """
    Octile Distance heuristic
    Combines Manhattan and Diagonal distance
    Formula: (sqrt(2) - 1) * min(dx, dy) + max(dx, dy)
    
    Suitable for: Grid-based movement with 8-connected neighbors
    Admissible: Yes
    Consistency: Yes
    More accurate than Manhattan for 8-connected grids
    """
    dx = abs(current[0] - goal[0])
    dy = abs(current[1] - goal[1])
    return (math.sqrt(2) - 1) * min(dx, dy) + max(dx, dy)


# Heuristic selection dictionary
HEURISTICS = {
    "manhattan": manhattan,
    "euclidean": euclidean,
    "diagonal": diagonal,
    "octile": octile
}


def get_heuristic(name: str):
    """Get heuristic function by name"""
    return HEURISTICS.get(name.lower(), manhattan)