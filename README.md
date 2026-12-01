# chinese-postman-gis

A first-principles, zero-dependency Python implementation of the **Chinese Postman Problem** (Route Inspection Problem), built from scratch to expose the graph theory and algorithms running underneath modern routing engines.

### The Core Intuition

Imagine you are tasked with inspecting every street in a neighborhood—a snowplow clearing roads, a sensor car mapping potholes, or a postman delivering mail. You must traverse every **edge** in the network at least once and return to where you started, while minimizing the total distance traveled.

If you are lucky, you can walk the entire map without repeating a single street. In graph theory, this is an **Eulerian circuit**, and it exists if and only if every intersection (vertex) has an **even number of connected roads** (even degree). Why? Because every time you enter an intersection along one road, you need a distinct, unvisited road to leave it. Roads at every intersection must pair up—one in, one out.

Real street networks break this symmetry. Whenever an intersection has an **odd** number of roads, you are mathematically guaranteed to get stranded there unless you walk at least one connected street a second time. 

Solving the Chinese Postman Problem comes down to restoring that parity as cheaply as possible:
1. Find every intersection with an odd degree.
2. Compute the shortest paths between them.
3. Pair them up so the sum of duplicated street lengths is minimized, turning the map into a balanced Eulerian graph.
4. Trace a single continuous loop across every original and duplicated edge.

### Why Build From Scratch?

Libraries like `osmnx` and `networkx` can solve route inspection in five lines of code—which is great for production, and terrible for understanding. Hiding the math behind heavy GIS wrappers makes it easy to treat routing as a black box.

This repository takes the opposite approach:
* **Pure Python core:** Zero third-party libraries for the algorithmic engine. Every data structure, priority queue, and graph traversal is explicit and readable.
* **Toy-first validation:** Every algorithm is verified on small, hand-traceable graphs before touching real-world map data.
* **Decoupled spatial layer:** Real OpenStreetMap extracts are cached locally and visualized in **QGIS**, keeping network I/O completely separated from core graph logic.

---

### Architecture & Build Roadmap

The engine is constructed in vertical slices, composing independent algorithms into a full routing pipeline:

- [x] **1. Graph Representation & Parity Check** (`postman.py`) — Sparse adjacency list modeling (`dict` of `dict`s) and odd-degree vertex detection.
- [ ] **2. Shortest-Path Engine** — Standalone Dijkstra’s algorithm built over Python’s `heapq` min-heap to compute pairwise distances between odd vertices.
- [ ] **3. Odd-Vertex Pairing** — Minimum-weight matching across odd-degree intersections to select optimal duplicate paths.
- [ ] **4. Eulerian Circuit Reconstruction** — Hierholzer’s algorithm to extract the final closed walk.
- [ ] **5. GIS & QGIS Integration** — Offline ingestion of local street network files and GeoJSON route export for spatial visualization in QGIS.

---

### Quickstart

Clone the repository and run the current engine inside an isolated virtual environment:

```bash
git clone [https://github.com/](https://github.com/)<your-username>/chinese-postman-gis.git
cd chinese-postman-gis

# Create and activate a clean virtual environment (Git Bash on Windows)
python -m venv .venv
source .venv/Scripts/activate

# Run the current implementation on the 4-node toy graph
python postman.py
```

### Repository Structure

```text
chinese-postman-gis/
├── postman.py        # Core graph representation and Chinese Postman solver
├── .gitignore        # Excludes .venv/ and Python bytecode caches
└── README.md
```