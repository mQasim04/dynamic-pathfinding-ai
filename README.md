# Dynamic Pathfinding Agent Visualizer

A real-time, interactive grid-based application built with **Pygame** to visualize how pathfinding algorithms navigate through a changing environment. This tool demonstrates the efficiency of **A\*** and **Greedy Best-First Search (GBFS)** when obstacles are added or removed dynamically.



## 🌟 Key Features

* **Real-time Adaptation:** The agent automatically recalculates its path if the environment changes or the current path is blocked.
* **Dual Algorithm Support:**
    * **A* Search:** Finds the shortest path by balancing cost and distance ($f = g + h$).
    * **GBFS:** Prioritizes speed by focusing solely on the estimated distance to the goal ($f = h$).
* **Heuristic Selection:** Choose between **Manhattan** and **Euclidean** distance formulas.
* **Interactive UI:** Custom dropdowns and buttons to control the simulation without restarting.
* **Live Metrics:** Tracks nodes visited, path length, and execution time in milliseconds.


## 🛠️ Technical Overview

### Algorithms & Heuristics
| Feature | Description |
| :--- | :--- |
| **A* Algorithm** | Guaranteed to find the shortest path in this grid setup. |
| **Greedy BFS** | Faster execution but often results in sub-optimal (longer) paths. |
| **Manhattan** | Calculated as $|x_1 - x_2| + |y_1 - y_2|$. Best for 4-directional grids. |
| **Euclidean** | Calculated as $\sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2}$. Standard straight-line distance. |

### Dynamic Environment
The simulation includes a `dynamic_update` function that has a small probability (3% per frame) of toggling obstacles. If an obstacle spawns on the agent's current path, the search function is triggered immediately to find a detour.


## 🚀 Getting Started

### Prerequisites
* Python 3.x
* Pygame library

### Installation
1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/mQasim04/dynamic-pathfinding-ai.git](https://github.com/mQasim04/dynamic-pathfinding-ai.git)
    cd dynamic-pathfinding-ai
    ```

2.  **Install Pygame:**
    ```bash
    pip install pygame
    ```

3.  **Run the application:**
    ```bash
    python main.py
    ```


## 🎮 How to Use

1.  **Configure:** Use the dropdown menus on the left panel to select your preferred algorithm and heuristic.
2.  **Start:** Click the **START** button. The agent will calculate the path from the top-left to the bottom-right.
3.  **Interact:** Watch the grid. **Red** cells are visited nodes, **Yellow** is the frontier (open set), and **Green** is the final path.
4.  **Reset:** Use the **RESET GRID** button to clear the board and generate a new random obstacle layout.


## 📂 File Structure
* `main.py` - Contains the logic for the Node class, Search algorithms, and the Pygame loop.
* `README.md` - Documentation for the project.


## 🤝 Contributing
Feel free to fork this project, report issues, or submit pull requests. Future plans include adding diagonal movement and manual obstacle placement!
