# Smart Network Logistics Engine (SNLE)

Course: COMP 251 - Data Structures and Algorithms
Term: Winter 2026 (UFV)
Project: Final Capstone (40%)

Name: Pratham Gupta
Student ID: 300214969

---

## Overview

SNLE is a command-line application that models a city courier delivery network
as a weighted directed graph. The program loads a network configuration from
`data/network.txt`, builds several custom data structures around it, and
exposes seven features through an interactive menu:

1. Display network summary
2. Find the shortest path between two nodes (Dijkstra)
3. Detect cycles in the network (DFS coloring)
4. Dispatch the highest-priority package (MaxHeap)
5. Look up a depot by name (custom hash map)
6. Autocomplete a depot name by prefix (trie)
7. Exit

## How to Run

From the project root:

```
python src/main.py
```

The program reads `data/network.txt` on startup, so run it from the project
root directory. There are no required runtime dependencies beyond the Python
standard library.

### Running the tests (optional)

```
pip install -r requirements.txt
pytest tests/
```

## Repository Structure

```
snle/
├── src/
│   ├── main.py       - CLI entry point and menu loop
│   ├── graph.py      - Graph class, Dijkstra, cycle detection
│   ├── heap.py       - Custom MinHeap and MaxHeap
│   ├── hashmap.py    - HashMap with separate chaining
│   ├── trie.py       - Trie for prefix autocomplete
│   └── utils.py      - Package / Depot classes + file parser
├── data/
│   └── network.txt   - Sample delivery network
├── tests/
│   └── test_snle.py  - pytest unit tests
├── README.md
└── requirements.txt
```

## Module Descriptions

| Module          | Data Structure / Algorithm                                                                   |
|-----------------|----------------------------------------------------------------------------------------------|
| `graph.py`      | Directed weighted graph (adjacency list). Dijkstra's shortest path. DFS cycle detection using three-color marking. Connected-components count. |
| `heap.py`       | `MinHeap` used by Dijkstra to always pull the closest unvisited node. `MaxHeap` used as the package dispatch queue (highest priority first). |
| `hashmap.py`    | Hash map using **separate chaining**. Each bucket holds a list of `(key, value)` pairs. Doubles capacity and rehashes when the load factor exceeds 0.7. |
| `trie.py`       | Trie with `insert`, `search` (exact match), and `starts_with` (returns every inserted word that begins with a given prefix). |
| `utils.py`      | `Package` and `Depot` helper classes. File parser that reads the three-section network format (`NODES`, `EDGES`, `PACKAGES`). |
| `main.py`       | Loads the data file, builds all four structures, and runs the menu loop. |

## Complexity Analysis

Notation: `V` = number of nodes, `E` = number of edges, `n` = number of items
in a structure, `L` = length of a word or prefix, `M` = total characters
across all matching words.

| Operation                               | Time                | Space        |
|-----------------------------------------|---------------------|--------------|
| Parse network file                      | O(V + E + P)        | O(V + E + P) |
| `Graph.add_edge`                        | O(1)                | O(1)         |
| `Graph.num_edges`                       | O(V)                | O(1)         |
| `Graph.connected_components`            | O(V + E)            | O(V + E)     |
| `Graph.dijkstra` (binary heap)          | O((V + E) log V)    | O(V)         |
| `Graph.detect_cycles` (DFS coloring)    | O(V + E)            | O(V)         |
| `MinHeap.push` / `MinHeap.pop`          | O(log n)            | O(n)         |
| `MaxHeap.enqueue` / `MaxHeap.dequeue`   | O(log n)            | O(n)         |
| `HashMap.insert` / `search` / `delete`  | O(1) average        | O(n)         |
| `HashMap._resize`                       | O(n)                | O(n)         |
| `Trie.insert` / `Trie.search`           | O(L)                | O(L)         |
| `Trie.starts_with`                      | O(L + M)            | O(M)         |

### Explanations

- **Dijkstra's `(V + E) log V`.** Each node gets extracted from the heap once
  (V pops, each log V), and each edge can trigger a heap push during
  relaxation (up to E pushes, each log V).
- **Cycle detection `V + E`.** Each node is painted exactly three times
  (WHITE → GRAY → BLACK) and each edge is inspected once during DFS.
- **Hash map amortized O(1).** With a good hash function keys distribute
  roughly uniformly, so average chain length stays near the load factor.
  Resize is O(n), but it happens at most O(log n) times across n insertions,
  so the amortized cost of insert stays constant.
- **Trie operations scale with word length, not vocabulary size.** Inserting
  or searching one word only walks L nodes regardless of how many other
  words are in the trie.

## Sample Run

Below is the actual output of running `python src/main.py` against the
sample `data/network.txt`:

```
Loaded network from .../data/network.txt

===== Smart Network Logistics Engine =====
1. Display Network Summary
2. Find Shortest Path
3. Detect Cycles
4. Dispatch Highest-Priority Package
5. Search Depot by Name
6. Autocomplete Depot Name
7. Exit
==========================================
Choose an option: 1

--- Network Summary ---
Nodes: 6
Edges: 6
Connected components: 1
Packages waiting in dispatch queue: 3

Choose an option: 2
Enter source node: DepotA
Enter destination node: ZoneSouth
Shortest path: DepotA -> WarehouseX -> ZoneSouth
Total cost: 5

Choose an option: 3
No cycles detected - the network is acyclic.

Choose an option: 4
Dispatched: Package(PKG003, priority=10, dest=DepotC, weight=0.8kg)
Remaining packages: 2

Choose an option: 4
Dispatched: Package(PKG001, priority=8, dest=ZoneNorth, weight=2.5kg)
Remaining packages: 1

Choose an option: 5
Enter depot name: DepotA
Found: Depot(DepotA, location=Sector-1, capacity=100, active)

Choose an option: 6
Enter prefix: Depot
Matches:
  - DepotA
  - DepotB
  - DepotC

Choose an option: 7
Goodbye!
```

Note that option 3 reports no cycles on this sample network because every
path eventually terminates at `ZoneNorth`, which has no outgoing edges. If
you want to see cycle detection trigger, you can add an edge such as
`ZoneNorth DepotA 1` to `data/network.txt`.

## Bonus Features Implemented

- **Unit tests (+2%)** — `tests/test_snle.py` contains 15 pytest test cases
  covering graph construction, Dijkstra (including the no-path case), cycle
  detection (present and absent), connected components, both heaps, hash
  map including resize behavior, trie insert/search/autocomplete, and the
  file parser.

All 15 tests pass. Example output from `pytest tests/`:

```
============================= 15 passed in 0.09s ==============================
```

---