*This project has been created as part of the 42 curriculum by mostoloz and javieort.*

# Description

A-Maze-ing is a Python project that focuses on the generation, validation, and visualization of mazes based on a configuration file. The main goal of the project is to create a maze that follows a precise set of rules: it must respect the given dimensions, contain valid entry and exit points, remain coherent between neighboring cells, and optionally be perfect, meaning there is exactly one path between the entrance and the exit.

The program reads the maze parameters from a text file, generates the maze using a random but reproducible process, and writes the result to an output file using a hexadecimal wall representation. Each cell of the maze is encoded with information about which walls are closed, making the structure easy to store and validate automatically. The output also includes the entry and exit coordinates, as well as the shortest path between them.

In addition to the file output, the project provides a visual representation of the maze. This allows the user to see the walls, the entry and exit points, and the solution path in a more intuitive way. The visual interface can be implemented either in the terminal or with a graphical library, depending on the chosen approach.

Another important part of the project is code reusability. The maze generation logic must be written in a way that can be imported and reused in future projects, which encourages clean architecture and modular design. Overall, A-Maze-ing combines algorithmic thinking, data handling, and visualization to build a complete and reusable maze generation tool.

# Instructions

## Requirements

- Python 3.10 or later
- pip
- make

---

## Installation

Clone the repository and move into the project folder:

```bash
git clone <repository_url>
cd a-maze-ing
```

Create the virtual environment and install dependencies:

```bash
make install
```

Activate the virtual environment:

```bash
source .env/bin/activate
```

---

## Running the Project

Run the maze generator using the default configuration file:

```bash
make run
```

Or directly with Python:

```bash
python3 a_maze_ing.py config.txt
```

---

## Debug Mode

Run the project using Python's built-in debugger:

```bash
make debug
```

---

## Linting

Run flake8 and mypy checks:

```bash
make lint
```

Run stricter static analysis:

```bash
make lint-strict
```

---

## Running Tests

Execute unit tests with pytest:

```bash
make test
```

---

## Building the Reusable Package

Build the reusable `mazegen` package:

```bash
make package
```

Generated files will appear inside the `dist/` directory.

---

## Cleaning the Project

Remove:

- cache files,
- temporary files,
- generated maze files,
- build artifacts,
- and the virtual environment.

```bash
make clean
```

---

# Configuration File

The project uses a configuration file with the following format:

```txt
KEY=VALUE
```

Lines beginning with `#` are ignored.

---

## Mandatory Configuration Keys

| Key | Description | Example |
|---|---|---|
| WIDTH | Maze width | WIDTH=20 |
| HEIGHT | Maze height | HEIGHT=15 |
| ENTRY | Entry coordinates | ENTRY=0,0 |
| EXIT | Exit coordinates | EXIT=19,14 |
| OUTPUT_FILE | Output filename | OUTPUT_FILE=maze.txt |
| PERFECT | Enable perfect maze generation | PERFECT=True |

---

## Optional Configuration Keys

| Key | Description | Example |
|---|---|---|
| SEED | Random seed for reproducibility | SEED=42 |

---

## Example Configuration File

```txt
WIDTH=15
HEIGHT=15
ENTRY=0,0
EXIT=14,14
OUTPUT_FILE=maze.txt
PERFECT=True
SEED=42
```

---

# Terminal Controls

When the program is running, the following menu is available:

```txt
=== A-Maze-ing ===
1. Re-generate a new maze
2. Show path from entry to exit
3. Rotate maze colors
4. Quit
```

---

## Available Actions

| Action | Description |
|---|---|
| Re-generate a new maze | Creates a new random maze using the current configuration |
| Show path from entry to exit | Displays the shortest valid path |
| Rotate maze colors | Changes the terminal wall colors |
| Quit | Exits the program |

---

# Output File Format

The generated maze is stored using hexadecimal wall encoding.

Each hexadecimal digit represents the walls of one cell:

| Bit | Direction |
|---|---|
| 0 | North |
| 1 | East |
| 2 | South |
| 3 | West |

Example:

```txt
A
```

Binary representation:

```txt
1010
```

Meaning:

- East wall closed
- West wall closed

After the maze data, the output file also contains:

- entry coordinates,
- exit coordinates,
- shortest path solution.

---

# Error Handling

The program handles:

- invalid configuration syntax,
- missing files,
- invalid coordinates,
- invalid maze dimensions,
- impossible maze configurations,
- malformed values.

All errors are displayed with explicit messages without crashing the program.

# Resources

## Documentation

- Python Official Documentation  
  <https://docs.python.org/3/>

- flake8 Documentation  
  <https://flake8.pycqa.org/>

- mypy Documentation  
  <https://mypy.readthedocs.io/>

- pytest Documentation  
  <https://docs.pytest.org/>

---

## Maze Generation Algorithms

- Maze Generation Algorithms Overview  
  <https://www.maze-generator.net/algorithms>

- Algorithm to Generate a Maze (Baeldung)  
  <https://www.baeldung.com/cs/maze-generation>

- DFS Maze Generator Explanation  
  <https://www.xepsa.net/curios/dfs-maze-generator/>

- Maze Generator using DFS  
  <https://dev.to/ziskand/maze-generation-with-dfs-3nem>

- Maze Generation Wikipedia  
  <https://en.wikipedia.org/wiki/Maze_generation_algorithm>

---

## DFS and BFS References

- DFS Tutorial and Graph Traversal  
  <https://8gwifi.org/tutorials/dsa/dfs.jsp>

- Maze Colouring with DFS and BFS  
  <https://node-security.com/posts/maze-colouring-with-dfs-and-bfs/>

---

## Additional Reading

- Jamis Buck — Mazes for Programmers  
  <https://weblog.jamisbuck.org/mazes/>

- Perfect Maze Research Paper  
  <https://www.sciencedirect.com/science/article/abs/pii/S0020025521002656>

---

# AI Usage

Artificial Intelligence tools were used during the project for:

- improving and organizing documentation,
- brainstorming project architecture,
- clarifying DFS/BFS maze generation concepts,
- reviewing README structure,
- improving code readability and explanations.

# Configuration File Structure and Format

The maze generator uses a plain text configuration file where each line contains a `KEY=VALUE` pair. Lines starting with `#` are ignored as comments. Every configuration file **must** have a `.txt` extension.

---

## Mandatory Keys

| Key | Description | Example | Notes |
|---|---|---|---|
| WIDTH | Width of the maze in number of cells | WIDTH=15 | Must be a positive integer |
| HEIGHT | Height of the maze in number of cells | HEIGHT=15 | Must be a positive integer |
| ENTRY | Coordinates of the maze entry | ENTRY=0,0 | Format: `x,y` inside maze bounds |
| EXIT | Coordinates of the maze exit | EXIT=14,14 | Format: `x,y` inside maze bounds, must be different from ENTRY |
| OUTPUT_FILE | Name of the output file | OUTPUT_FILE=.mazegen/maze.txt | Must end with `.txt` |
| PERFECT | Generate a perfect maze (single path between entry and exit) | PERFECT=False | Boolean: `True` or `False` |
| ALGORITHM | Maze generation algorithm | ALGORITHM=bfs | Only `bfs` or `dfs` allowed |

---

## Optional Keys

| Key | Description | Example | Notes |
|---|---|---|---|
| SEED | Random seed for reproducibility | SEED=42 | Positive integer |

---

## Example Configuration File

```txt
WIDTH=15
HEIGHT=15
ENTRY=0,0
EXIT=14,14
OUTPUT_FILE=.mazegen/maze.txt
PERFECT=False
ALGORITHM=bfs
SEED=42
```

# Algorithms used 

## Maze generation

The maze is generated with a MazeGenerator class using recursive backtracking, a randomized depth-first approach. Starting from one cell, it explores an unvisited neighbor, removes the wall between them, and continues until the maze is fully carved. This creates a connected maze with a natural winding structure and supports the project’s perfect-maze mode. If it is not perfect random extra walls will be removed.

The generator also supports an optional seed for reproducibility and inserts the 42 pattern when the board is large enough.

## Pathfinding

The shortest path from the entry to the exit is found with breadth-first search in solver.py. Unlike the depth-first generation step, breadth-first search explores the maze level by level, which guarantees the first time it reaches the exit is through the shortest valid path.

## Why this algorithm

Recursive backtracking is simple and efficient because it naturally carves passages between adjacent cells. Breadth-first search complements it by guaranteeing the shortest path without extra validations.

# Reusable Parts of the Code

The code has been structured to maximize reusability in future projects. The key reusable components are:

## Maze Generation Module

The `MazeGenerator` class is implemented in a standalone module and can be imported into other projects. This allows the maze generation logic to be reused without modification.  

For example, in a **Pac-Man project**, the same maze generator can be used to create the game map, ensuring fully connected paths and valid walls. You can simply instantiate the generator with the desired size and algorithm, then call `generate_maze()` to obtain a playable maze.

## Flood-Fill / Pathfinding Logic

The same flood-fill and shortest-path logic used to compute the solution in this project can be reused for:

- Measuring distances in a Pac-Man map.
- Calculating AI movement or ghost paths.
- Validating map connectivity.

By separating maze generation and pathfinding into reusable functions, both components can be directly integrated into other projects without rewriting the core logic.  

# Team and Project Management

## Roles of Each Team Member

- **Mostoloz**: Primarily focused on the algorithmic part of the project, implementing the maze generation logic and ensuring correctness.  
- **Javieort**: Focused on project organization, configuration management, and visual design.  

Both members contributed equally to all parts of the project, collaborating closely to ensure a balanced workload and consistent quality.

## Project Planning and Progress

The project was completed with a reasonable and steady progress. Core functionality was prioritized first, while bonus features were left for the final stages.  

**Bonus examples implemented:**  

- Creation of mazes using the BFS algorithm.  
- Added extra colors beyond the required ones for enhanced visual presentation.

## What Worked Well and What Could Be Improved

- The collaboration between team members worked exceptionally well; tasks were divided according to strengths and handled efficiently.  
- No significant issues or blockers were encountered during development.  
- Future improvements could include adding more interactive features or additional maze generation algorithms.

## Tools and Support

- Our strong teamwork and complementary skills were essential in maintaining productivity and project quality.  
- Peer support and validation were also valuable, ensuring our work was correct and aligned with project expectations.  
