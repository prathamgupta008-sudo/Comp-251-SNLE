# Entry point for the Smart Network Logistics Engine.
# Run with:  python src/main.py

import os
import sys

# Make sure Python can find the other modules in this folder.
# This lets us run the script as `python src/main.py` from the project root.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from graph import Graph
from heap import MaxHeap
from hashmap import HashMap
from trie import Trie
from utils import Depot, parse_network_file


def build_system(filepath):
    """Load the file and construct all data structures we need."""
    nodes, edges, packages = parse_network_file(filepath)

    # Graph
    graph = Graph()
    for name in nodes:
        graph.add_node(name)
    for source, destination, weight in edges:
        graph.add_edge(source, destination, weight)

    # Hash map of depots. The file doesn't provide metadata so we generate
    # some sensible defaults for each node.
    depot_map = HashMap()
    for i in range(len(nodes)):
        name = nodes[i]
        depot = Depot(name,
                      location="Sector-" + str(i + 1),
                      capacity=100 + i * 10,
                      active=True)
        depot_map.insert(name, depot)

    # Trie of depot names (for autocomplete)
    name_trie = Trie()
    for name in nodes:
        name_trie.insert(name)

    # Priority queue of packages
    package_queue = MaxHeap()
    for pkg in packages:
        package_queue.enqueue(pkg)

    return graph, depot_map, name_trie, package_queue


def show_menu():
    print()
    print("===== Smart Network Logistics Engine =====")
    print("1. Display Network Summary")
    print("2. Find Shortest Path")
    print("3. Detect Cycles")
    print("4. Dispatch Highest-Priority Package")
    print("5. Search Depot by Name")
    print("6. Autocomplete Depot Name")
    print("7. Exit")
    print("==========================================")


def display_summary(graph, package_queue):
    # Print basic info about the loaded network
    print()
    print("--- Network Summary ---")
    print("Nodes:", graph.num_nodes())
    print("Edges:", graph.num_edges())
    print("Connected components:", graph.connected_components())
    print("Packages waiting in dispatch queue:", len(package_queue))


def find_shortest_path(graph):
    # Ask the user for source/destination and run Dijkstra
    source = input("Enter source node: ").strip()
    destination = input("Enter destination node: ").strip()

    path, cost = graph.dijkstra(source, destination)
    if path is None:
        print("No path exists from", source, "to", destination + ".")
    else:
        print("Shortest path:", " -> ".join(path))
        print("Total cost:", cost)


def detect_cycles(graph):
    # Run cycle detection and report results
    has_cycle, nodes_in_cycle = graph.detect_cycles()
    if has_cycle:
        print("Cycle detected in the network.")
        print("Nodes involved:", ", ".join(nodes_in_cycle))
    else:
        print("No cycles detected - the network is acyclic.")


def dispatch_package(package_queue):
    # Pop the top-priority package and show what was dispatched
    if package_queue.is_empty():
        print("No packages in the dispatch queue.")
        return
    pkg = package_queue.dequeue()
    print("Dispatched:", pkg)
    print("Remaining packages:", len(package_queue))


def search_depot(depot_map):
    # Hash map lookup by depot name
    name = input("Enter depot name: ").strip()
    depot = depot_map.search(name)
    if depot is None:
        print("Depot '" + name + "' not found.")
    else:
        print("Found:", depot)


def autocomplete_depot(name_trie):
    # Trie-based prefix search
    prefix = input("Enter prefix: ").strip()
    matches = name_trie.starts_with(prefix)
    if len(matches) == 0:
        print("No matching depot names.")
    else:
        print("Matches:")
        for name in matches:
            print("  -", name)


def main():
    # Work out where the data file lives relative to this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(script_dir, "..", "data", "network.txt")

    if not os.path.exists(data_path):
        print("Error: could not find data file at", data_path)
        return

    graph, depot_map, name_trie, package_queue = build_system(data_path)
    print("Loaded network from", data_path)

    # Main menu loop
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            display_summary(graph, package_queue)
        elif choice == "2":
            find_shortest_path(graph)
        elif choice == "3":
            detect_cycles(graph)
        elif choice == "4":
            dispatch_package(package_queue)
        elif choice == "5":
            search_depot(depot_map)
        elif choice == "6":
            autocomplete_depot(name_trie)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please pick a number from 1 to 7.")


if __name__ == "__main__":
    main()
