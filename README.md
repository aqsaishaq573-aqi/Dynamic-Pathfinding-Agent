# Dynamic Pathfinding Agent

A comprehensive implementation of intelligent pathfinding algorithms with dynamic obstacle handling in a grid-based environment.

## Features

### 1. **Algorithms**
- **A* Search**: Optimal pathfinding using both path cost (g) and heuristic (h)
  - Formula: f(n) = g(n) + h(n)
  - Guarantees optimal path if heuristic is admissible
  - Best for: Finding optimal paths efficiently

- **Greedy Best-First Search**: Fast heuristic-only search
  - Formula: f(n) = h(n)
  - Faster but may not find optimal path
  - Best for: Quick approximations when speed matters

### 2. **Heuristics**
- **Manhattan Distance**: |x₁-x₂| + |y₁-y₂| (4-connected grids)
- **Euclidean Distance**: √((x₁-x₂)² + (y₁-y₂)²) (any grid)
- **Chebyshev (Diagonal)**: max(|x₁-x₂|, |y₁-y₂|) (8-connected grids)

### 3. **Dynamic Features**
- Random obstacle spawning during search
- Automatic path re-planning when obstacles block current path
- Real-time visualization of search progress
- Metrics tracking (nodes visited, path cost, execution time)

### 4. **GUI Features**
- Interactive grid with click-to-toggle obstacles
- Real-time visualization with color coding
- Customizable grid size and obstacle density
- Algorithm and heuristic selection
- Metrics dashboard showing search statistics
- Dynamic mode toggle for real-time obstacle handling

## Installation

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/aqsaishaQ573-aqi/Dynamic-Pathfinding-Agent.git
   cd Dynamic-Pathfinding-Agent
   ```

2. **Create virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

```bash
python main.py
```

The GUI window will open with the following controls:

### Controls

**Grid Configuration:**
- Set grid rows and columns (5-30)
- Set obstacle density percentage (0-50%)
- Click "Generate Grid" to create a new grid

**Algorithm Selection:**
- Choose between A* and Greedy Best-First Search
- Select heuristic (Manhattan, Euclidean, or Diagonal)
- Toggle Dynamic Mode for real-time obstacles

**Interaction:**
- Click grid cells to manually place/remove obstacles
- Click "Start Search" to begin pathfinding
- Click "Reset Grid" to clear search visualization

### Grid Visualization

**Color Coding:**
- 🟢 **Green**: Start position
- 🔴 **Red**: Goal position
- ⬛ **Black**: Obstacles (walls)
- 🟡 **Yellow**: Frontier nodes (in priority queue)
- 🔵 **Light Blue**: Visited nodes (explored)
- 🟣 **Purple**: Final path

## File Structure

```
Dynamic-Pathfinding-Agent/
├── main.py              # GUI application (Tkinter)
├── grid.py             # Grid and cell management
├── algorithms.py       # A*, Greedy BFS, BFS implementations
├── heuristics.py       # Manhattan, Euclidean, Diagonal distances
├── dynamic.py          # Dynamic obstacle handling
├── requirements.txt    # Project dependencies
└── README.md          # This file
```

## Algorithm Comparison

### A* Search
- **Time Complexity**: O(b^d) - generally fast
- **Space Complexity**: O(b^d)
- **Optimality**: Yes (with admissible heuristic)
- **Completeness**: Yes
- **Best for**: Finding optimal paths

Example output:
```
Grid: 15x20 with 30% obstacles
Algorithm: A*
Heuristic: Manhattan
Nodes Visited: 145
Path Cost: 28
Execution Time: 12.45ms
```

### Greedy Best-First Search
- **Time Complexity**: O(b^m) - potentially faster
- **Space Complexity**: O(b^m)
- **Optimality**: No
- **Completeness**: No (may fail to find path)
- **Best for**: Quick approximations

Example output:
```
Grid: 15x20 with 30% obstacles
Algorithm: Greedy BFS
Heuristic: Manhattan
Nodes Visited: 98
Path Cost: 32
Execution Time: 8.32ms
```

## Heuristic Analysis

### Manhattan Distance
- **Formula**: |Δx| + |Δy|
- **Suitable for**: 4-connected grids (up, down, left, right)
- **Admissible**: Yes
- **Performance**: Good balance of accuracy and speed

### Euclidean Distance
- **Formula**: √(Δx² + Δy²)
- **Suitable for**: Any grid type
- **Admissible**: Yes
- **Performance**: More accurate but slower calculations

### Chebyshev (Diagonal)
- **Formula**: max(|Δx|, |Δy|)
- **Suitable for**: 8-connected grids (includes diagonals)
- **Admissible**: Yes
- **Performance**: Matches actual distance for 8-connected movement

## Dynamic Mode

When enabled, Dynamic Mode simulates real-world pathfinding:

1. **Agent calculates initial path** using selected algorithm
2. **Agent moves along path** while obstacles spawn randomly
3. **Detection**: If new obstacle blocks path, agent detects collision
4. **Re-planning**: Agent immediately calculates new path from current position
5. **Optimization**: Only replans if obstacle is on current path

### Performance Metrics
- Replans Count: Number of times path was recalculated
- Obstacles Spawned: Total new obstacles created
- Final Path Length: Actual path taken with replans

## Best Case vs Worst Case Scenarios

### A* Best Case
- **Setup**: Small grid, sparse obstacles, start near goal
- **Performance**: Few nodes explored, quick solution
- **Nodes Visited**: ~10-20
- **Execution Time**: <5ms

### A* Worst Case
- **Setup**: Large grid, dense obstacles, start far from goal
- **Performance**: Many nodes must be explored
- **Nodes Visited**: 1000+
- **Execution Time**: >100ms

## Troubleshooting

**Q: "Python not found" error**
- Ensure Python 3.7+ is installed
- Check that Python is added to system PATH
- Try `python3` instead of `python`

**Q: "No path found" message**
- Increase grid size for more possible paths
- Decrease obstacle density
- Ensure start and goal are not blocked

**Q: Search is very slow**
- Reduce grid size
- Decrease obstacle density
- Try Greedy BFS instead of A*

**Q: GUI not responding**
- Search runs in background thread
- Wait for completion before starting new search
- Check console for error messages

## Technical Details

### Cell Data Structure
```python
Cell:
  - position (row, col)
  - is_wall: Boolean
  - is_visited: Boolean
  - is_frontier: Boolean
  - is_path: Boolean
  - g_cost: Cost from start
  - h_cost: Heuristic estimate to goal
  - f_cost: Total estimated cost
  - parent: Previous cell in path
```

### Priority Queue Implementation
- Uses Python's `heapq` module
- Heap property ensures O(log n) insertion/removal
- Enables efficient exploration of promising nodes first

### Path Reconstruction
- Backtracking from goal to start using parent pointers
- O(n) time complexity where n = path length
- Memory efficient (only stores parent references)

## Performance Optimization Tips

1. **Grid Size**: Smaller grids solve faster
   - 10x10: ~1ms
   - 20x20: ~5-10ms
   - 30x30: ~20-50ms

2. **Obstacle Density**: More obstacles = longer search
   - 0% obstacles: Shortest path, very few nodes
   - 30% obstacles: Balanced
   - 50% obstacles: Many detours needed

3. **Heuristic Selection**:
   - Manhattan: Default, reliable
   - Euclidean: More computation but better guidance
   - Diagonal: Only for 8-connected movement

4. **Algorithm Choice**:
   - A*: Best for optimal solutions
   - Greedy: When speed is critical

## References

- Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). "A Formal Basis for the Heuristic Determination of Minimum Cost Paths"
- Korf, R. E. (1990). "Real-time heuristic search"
- Russell, S., & Norvig, P. (2009). "Artificial Intelligence: A Modern Approach"

## Author

**Aqsa Ishaaq** (aqsaishaQ573-aqi)
- National University of Computer & Emerging Sciences
- Chiniot-Faisalabad Campus

## License

This project is open source and available for educational purposes.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review code comments in source files
3. Open an issue on GitHub

---

**Happy Pathfinding!** 🚀