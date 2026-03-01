import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
from grid import Grid
from algorithms import AStar, GreedyBestFirstSearch
from heuristics import manhattan, euclidean, diagonal
from dynamic import DynamicMode

class PathfindingGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Dynamic Pathfinding Agent")
        self.root.geometry("1200x800")
        
        self.grid = None
        self.canvas = None
        self.cell_size = 30
        self.running = False
        self.searching = False
        
        # Setup UI
        self.setup_ui()
        
    def setup_ui(self):
        # Top control panel
        control_frame = ttk.Frame(self.root)
        control_frame.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)
        
        # Grid size controls
        ttk.Label(control_frame, text="Grid Size:").pack(side=tk.LEFT, padx=5)
        ttk.Label(control_frame, text="Rows:").pack(side=tk.LEFT, padx=5)
        self.rows_var = tk.IntVar(value=15)
        ttk.Spinbox(control_frame, from_=5, to=30, textvariable=self.rows_var, width=5).pack(side=tk.LEFT, padx=5)
        
        ttk.Label(control_frame, text="Cols:").pack(side=tk.LEFT, padx=5)
        self.cols_var = tk.IntVar(value=20)
        ttk.Spinbox(control_frame, from_=5, to=30, textvariable=self.cols_var, width=5).pack(side=tk.LEFT, padx=5)
        
        # Obstacle density
        ttk.Label(control_frame, text="Obstacle Density (%):").pack(side=tk.LEFT, padx=5)
        self.density_var = tk.IntVar(value=30)
        ttk.Spinbox(control_frame, from_=0, to=50, textvariable=self.density_var, width=5).pack(side=tk.LEFT, padx=5)
        
        # Create grid button
        ttk.Button(control_frame, text="Generate Grid", command=self.generate_grid).pack(side=tk.LEFT, padx=5)
        
        # Second control panel
        control_frame2 = ttk.Frame(self.root)
        control_frame2.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)
        
        # Algorithm selection
        ttk.Label(control_frame2, text="Algorithm:").pack(side=tk.LEFT, padx=5)
        self.algo_var = tk.StringVar(value="A*")
        ttk.Combobox(control_frame2, textvariable=self.algo_var, values=["A*", "Greedy Best-First"], state="readonly", width=20).pack(side=tk.LEFT, padx=5)
        
        # Heuristic selection
        ttk.Label(control_frame2, text="Heuristic:").pack(side=tk.LEFT, padx=5)
        self.heuristic_var = tk.StringVar(value="Manhattan")
        ttk.Combobox(control_frame2, textvariable=self.heuristic_var, values=["Manhattan", "Euclidean", "Diagonal"], state="readonly", width=15).pack(side=tk.LEFT, padx=5)
        
        # Dynamic mode checkbox
        self.dynamic_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(control_frame2, text="Enable Dynamic Mode", variable=self.dynamic_var).pack(side=tk.LEFT, padx=5)
        
        # Search button
        ttk.Button(control_frame2, text="Start Search", command=self.start_search).pack(side=tk.LEFT, padx=5)
        
        # Reset button
        ttk.Button(control_frame2, text="Reset Grid", command=self.reset_grid).pack(side=tk.LEFT, padx=5)
        
        # Main content area
        content_frame = ttk.Frame(self.root)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Canvas for grid
        canvas_frame = ttk.LabelFrame(content_frame, text="Grid Visualization", height=600)
        canvas_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        self.canvas = tk.Canvas(canvas_frame, bg='white', cursor="cross")
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas.bind("<Button-1>", self.on_canvas_click)
        
        # Metrics panel
        metrics_frame = ttk.LabelFrame(content_frame, text="Metrics Dashboard", width=200)
        metrics_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=5)
        metrics_frame.pack_propagate(False)
        
        ttk.Label(metrics_frame, text="Statistics:", font=("Arial", 10, "bold")).pack(pady=10)
        
        ttk.Label(metrics_frame, text="Nodes Visited:").pack(anchor=tk.W, padx=10)
        self.nodes_visited_label = ttk.Label(metrics_frame, text="0", font=("Arial", 10, "bold"), foreground="red")
        self.nodes_visited_label.pack(anchor=tk.W, padx=20)
        
        ttk.Label(metrics_frame, text="Path Cost:").pack(anchor=tk.W, padx=10, pady=(10, 0))
        self.path_cost_label = ttk.Label(metrics_frame, text="0", font=("Arial", 10, "bold"), foreground="green")
        self.path_cost_label.pack(anchor=tk.W, padx=20)
        
        ttk.Label(metrics_frame, text="Execution Time (ms):").pack(anchor=tk.W, padx=10, pady=(10, 0))
        self.exec_time_label = ttk.Label(metrics_frame, text="0", font=("Arial", 10, "bold"), foreground="blue")
        self.exec_time_label.pack(anchor=tk.W, padx=20)
        
        # Legend
        ttk.Label(metrics_frame, text="Legend:", font=("Arial", 10, "bold")).pack(pady=(20, 10))
        
        legend_items = [
            ("Start", "green"),
            ("Goal", "red"),
            ("Wall", "black"),
            ("Frontier", "yellow"),
            ("Visited", "lightblue"),
            ("Path", "purple")
        ]
        
        for label, color in legend_items:
            item_frame = ttk.Frame(metrics_frame)
            item_frame.pack(anchor=tk.W, padx=10, pady=2)
            tk.Canvas(item_frame, width=15, height=15, bg=color, highlightthickness=0).pack(side=tk.LEFT, padx=5)
            ttk.Label(item_frame, text=label).pack(side=tk.LEFT)
    
    def generate_grid(self):
        rows = self.rows_var.get()
        cols = self.cols_var.get()
        density = self.density_var.get()
        
        self.grid = Grid(rows, cols)
        self.grid.generate_maze(density)
        self.draw_grid()
    
    def draw_grid(self):
        if not self.grid:
            return
        
        self.canvas.delete("all")
        rows, cols = self.grid.rows, self.grid.cols
        
        for i in range(rows):
            for j in range(cols):
                x1 = j * self.cell_size
                y1 = i * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size
                
                cell = self.grid.grid[i][j]
                
                if cell.is_wall:
                    color = "black"
                elif (i, j) == self.grid.start:
                    color = "green"
                elif (i, j) == self.grid.goal:
                    color = "red"
                elif cell.is_frontier:
                    color = "yellow"
                elif cell.is_visited:
                    color = "lightblue"
                elif cell.is_path:
                    color = "purple"
                else:
                    color = "white"
                
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="gray")
    
    def on_canvas_click(self, event):
        if not self.grid:
            return
        
        col = event.x // self.cell_size
        row = event.y // self.cell_size
        
        if 0 <= row < self.grid.rows and 0 <= col < self.grid.cols:
            # Toggle wall
            self.grid.grid[row][col].is_wall = not self.grid.grid[row][col].is_wall
            self.draw_grid()
    
    def start_search(self):
        if not self.grid:
            messagebox.showwarning("Warning", "Please generate a grid first!")
            return
        
        if self.searching:
            messagebox.showwarning("Warning", "Search already in progress!")
            return
        
        # Run search in separate thread
        thread = threading.Thread(target=self.run_search)
        thread.daemon = True
        thread.start()
    
    def run_search(self):
        self.searching = True
        self.root.after(0, self.reset_grid)
        
        algo_name = self.algo_var.get()
        heuristic_name = self.heuristic_var.get()
        dynamic_enabled = self.dynamic_var.get()
        
        # Select heuristic
        if heuristic_name == "Manhattan":
            heuristic = manhattan
        elif heuristic_name == "Euclidean":
            heuristic = euclidean
        else:
            heuristic = diagonal
        
        # Select algorithm
        if algo_name == "A*":
            algorithm = AStar(self.grid, heuristic)
        else:
            algorithm = GreedyBestFirstSearch(self.grid, heuristic)
        
        start_time = time.time()
        
        if dynamic_enabled:
            dynamic = DynamicMode(self.grid, algorithm)
            path = dynamic.search_with_dynamic_obstacles()
        else:
            path = algorithm.search()
        
        exec_time = (time.time() - start_time) * 1000  # Convert to ms
        
        # Update grid visualization
        self.root.after(0, self.draw_grid)
        
        # Update metrics
        nodes_visited = len([cell for row in self.grid.grid for cell in row if cell.is_visited])
        path_cost = len(path) if path else 0
        
        self.root.after(0, lambda: self.nodes_visited_label.config(text=str(nodes_visited)))
        self.root.after(0, lambda: self.path_cost_label.config(text=str(path_cost)))
        self.root.after(0, lambda: self.exec_time_label.config(text=f"{exec_time:.2f}"))
        
        if path:
            messagebox.showinfo("Success", f"Path found! Cost: {path_cost}, Time: {exec_time:.2f}ms")
        else:
            messagebox.showwarning("Failed", "No path found!")
        
        self.searching = False
    
    def reset_grid(self):
        if self.grid:
            for row in self.grid.grid:
                for cell in row:
                    cell.is_visited = False
                    cell.is_frontier = False
                    cell.is_path = False
            self.draw_grid()

if __name__ == "__main__":
    root = tk.Tk()
    gui = PathfindingGUI(root)
    root.mainloop()