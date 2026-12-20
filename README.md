# Energy-Efficient Robot Navigation

![Python](https://img.shields.io/badge/Python-3.12-blue)
![NumPy](https://img.shields.io/badge/NumPy-Numerical_Computing-blue)
![Algorithms](https://img.shields.io/badge/Algorithms-Dijkstra_%7C_BFS-green)
![Domain](https://img.shields.io/badge/Domain-Robotics-orange)

An algorithmic exploration of energy-aware robot navigation in weighted grid environments, investigating the distinction between shortest-distance routing and minimum-energy path planning through graph search, terrain modification and experimental evaluation.

Developed during the Technology Robotix Society Winter School on AI & Robotics 2026 at IIT Kharagpur.

## Overview

Conventional shortest-path navigation often minimizes the number of movements required to reach a destination. However, in environments with heterogeneous terrain, different movements may incur different energy costs.

This project models navigation as a weighted graph optimization problem and investigates how energy-aware routing can reduce traversal costs without necessarily increasing the number of movements.

The implementation compares Breadth-First Search (BFS) with Dijkstra's algorithm, evaluates path replanning under modified terrain conditions, and analyzes the sensitivity of optimal routes to changing traversal costs.

## Key Results

| Experiment | Baseline energy | Optimized energy | Reduction |
|---|---:|---:|---:|
| BFS vs Dijkstra | 36 | 16 | 55.56% |
| Terrain modification and replanning | 35 | 21 | 40.00% |

Both comparisons involve paths containing eight movements.

These results represent simulated traversal costs in the experimental grid, rather than physical energy measurements.

## Navigation Architecture

```mermaid
flowchart TD
    A[Weighted Terrain Grid] --> B[Implicit Graph Representation]
    B --> C[Four-Directional Neighbor Generation]
    C --> D[Breadth-First Search]
    C --> E[Dijkstra Algorithm]
    D --> F[Minimum-Step Path]
    E --> G[Minimum-Energy Path]
    F --> H[Path and Energy Evaluation]
    G --> H
    H --> I[Comparative Analysis]
    J[Terrain Cost Modification] --> K[Recompute Optimal Path]
    K --> L[Replanning Evaluation]
    J --> M[Terrain Sensitivity Analysis]
```

## Mathematical Formulation

### Weighted Environment

The environment is represented as a two-dimensional grid in which each cell contains a positive traversal cost.

Each cell corresponds to a vertex in an implicit graph. Edges connect horizontally and vertically adjacent cells.

For a movement from vertex $u$ to vertex $v$, the edge weight is defined as:

$$
w(u,v)=c(v)
$$

where $c(v)$ represents the traversal cost of entering the destination cell.

Diagonal movements are not permitted.

### Optimization Objective

For a path consisting of vertices $v_0,v_1,\ldots,v_k$, the total energy cost is:

$$
E(P)=\sum_{i=1}^{k}c(v_i)
$$

The starting cell is excluded from the traversal cost.

The energy-aware navigation objective is:

$$
P^*=\arg\min_{P:s\rightarrow g}E(P)
$$

where $s$ is the starting position and $g$ is the destination.

In contrast, BFS minimizes the number of edges traversed rather than the weighted energy cost.

## Algorithm Implementation

### Dijkstra's Algorithm

Dijkstra's algorithm computes the minimum accumulated traversal cost using a min-priority queue.

The implementation uses:

- A binary min-heap through Python's heapq module.
- A distance dictionary for minimum discovered costs.
- A visited set to avoid repeated vertex expansion.
- A parent dictionary for path reconstruction.
- Early termination when the destination is finalized.

The relaxation operation is defined as:

$$
d(v)=\min(d(v),d(u)+w(u,v))
$$

Because the experimental traversal costs are positive, Dijkstra's algorithm guarantees a minimum-cost path.

### Breadth-First Search

BFS explores vertices in increasing order of their distance from the starting position, measured in number of movements.

The implementation uses a FIFO queue through collections.deque and a parent dictionary that also tracks discovered vertices.

Although BFS guarantees a minimum-step path, it does not guarantee minimum energy consumption in a weighted environment.

### Path Reconstruction

Both algorithms maintain predecessor information during graph traversal.

The final path is reconstructed by tracing parent vertices backward from the destination to the starting position and reversing the resulting sequence.

### Computational Complexity

Let V represent the number of vertices and E represent the number of graph edges.

| Algorithm | Time complexity | Auxiliary space |
|---|---|---|
| BFS | O(V + E) | O(V) |
| Dijkstra with binary heap | O((V + E) log V) | O(V + E) |

For a four-connected grid, E = O(V). Consequently, BFS requires O(V) time, while Dijkstra requires O(V log V) time. Both require O(V) auxiliary space in this environment.

## Experimental Evaluation

### Experiment 1: Minimum-Energy Navigation

The initial environment consists of a 5 x 5 weighted grid with starting position (0, 0) and destination (4, 4).

Dijkstra's algorithm identifies a minimum-energy route through lower-cost terrain.

![Minimum energy path](assets/minimum_energy_path.png)

**Results**

- Total traversal cost: 16
- Number of movements: 8

The accumulated energy cost is independently verified by summing the traversal costs of the cells along the reconstructed path.

### Experiment 2: BFS vs Dijkstra

BFS and Dijkstra are evaluated on the same terrain configuration with identical starting and destination positions.

![Path comparison](assets/path_comparison.png)

| Metric | BFS | Dijkstra |
|---|---:|---:|
| Number of movements | 8 | 8 |
| Total energy cost | 36 | 16 |

![Energy comparison](assets/energy_comparison.png)

The percentage reduction in energy cost is calculated as:

$$
\frac{36-16}{36}\times100=55.56\%
$$

Despite producing paths of equal length, the two algorithms exhibit substantially different traversal costs.

This demonstrates the importance of incorporating terrain-dependent weights into the navigation objective.

### Experiment 3: Terrain Modification and Path Replanning

To investigate navigation under changing environmental conditions, the traversal cost of cell (2, 2) is increased from 1 to 20.

The original route is compared with a newly optimized route computed using Dijkstra's algorithm.

![Terrain replanning](assets/terrain_replanning.png)

| Scenario | Energy cost |
|---|---:|
| Original path on original terrain | 16 |
| Original path on modified terrain | 35 |
| Replanned path on modified terrain | 21 |

Recomputing the optimal route reduces the traversal cost on the modified terrain by 14 units, corresponding to a 40% reduction relative to retaining the original route.

Both the original and replanned routes contain eight movements.

The experiment demonstrates the benefit of recomputing routes when environmental traversal costs change.

### Experiment 4: Terrain Cost Sensitivity

The traversal cost of cell (2, 2) is varied from 1 to 10, and the minimum-energy path is recomputed for each configuration.

![Terrain sensitivity](assets/terrain_sensitivity.png)

| Cell cost | Minimum energy | Selected path uses cell |
|---:|---:|---|
| 1 | 16 | Yes |
| 2 | 17 | Yes |
| 3 | 18 | Yes |
| 4 | 19 | Yes |
| 5 | 20 | Yes |
| 6 | 21 | Yes |
| 7 | 21 | No |
| 8 | 21 | No |
| 9 | 21 | No |
| 10 | 21 | No |

The minimum energy initially increases linearly with the modified cell cost before reaching a plateau.

At a cell cost of 6, routes through and around the modified cell can achieve the same minimum energy of 21. From cost 7 onward, the selected optimal route avoids the increasingly expensive cell.

This illustrates how changes in local traversal costs influence global routing decisions.

## Technology Stack

| Technology | Application |
|---|---|
| Python | Algorithm implementation |
| NumPy | Weighted grid representation |
| Matplotlib | Experimental visualization |
| heapq | Priority queue operations |
| collections.deque | BFS queue management |
| Jupyter Notebook | Interactive experimentation |
| nbconvert | Reproducible notebook execution |

## Repository Structure

```text
energy-efficient-robot-navigation/
|
|-- assets/
|   |-- minimum_energy_path.png
|   |-- path_comparison.png
|   |-- energy_comparison.png
|   |-- terrain_replanning.png
|   `-- terrain_sensitivity.png
|
|-- energy_navigation.ipynb
|-- extract_assets.py
|-- requirements.txt
|-- .gitignore
`-- README.md
```

## Installation and Reproduction

### Clone the repository

```bash
git clone https://github.com/swastikad-kgp/energy-efficient-robot-navigation.git
cd energy-efficient-robot-navigation
```

### Create a virtual environment

Python 3.12 is recommended.

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate on Linux or macOS:

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

The pinned dependency versions were generated in a Windows Python 3.12 environment. Other platforms may require adjustments.

### Execute the notebook

Open energy_navigation.ipynb in a Jupyter-compatible editor and select the project environment, or execute it through the terminal:

```bash
python -m nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=300 energy_navigation.ipynb
```

### Regenerate experimental visualizations

```bash
python extract_assets.py
```

The extraction script retrieves the five experimental PNG visualizations directly from the executed notebook.

## Limitations

- Experiments are conducted on a small simulated grid.
- Traversal costs are abstract energy units rather than measured physical quantities.
- Robot dynamics, acceleration, turning costs and battery characteristics are not modelled.
- Movement is restricted to four-connected grid navigation.
- Terrain modifications are evaluated between planning runs rather than during continuous robot motion.
- Replanning recomputes Dijkstra's algorithm from the starting position instead of incrementally updating the existing solution.
- Reported improvements are specific to the experimental terrain configurations.

## Future Directions

- A* search with admissible energy-aware heuristics.
- Incremental replanning using D* Lite or Lifelong Planning A*.
- Larger and procedurally generated terrain environments.
- Obstacle-aware and multi-objective path planning.
- Orientation-dependent movement and turning costs.
- Runtime and memory benchmarking across different grid sizes.
- Integration with physical robot energy models and sensor-derived terrain estimates.

## Conclusion

This project demonstrates that shortest-distance navigation and energy-optimal navigation represent distinct optimization objectives in heterogeneous environments.

By combining weighted graph search, comparative algorithm evaluation, terrain modification and sensitivity analysis, the implementation provides an experimental foundation for understanding energy-aware robotic path planning.

## Author

Swastika Dash

Indian Institute of Technology Kharagpur

A technical learning project exploring graph algorithms, energy-aware robotic navigation and weighted path optimization through algorithmic implementation and experimental evaluation.
