# Unit tests for the SNLE project.
# Run from the project root with:  pytest tests/

import os
import sys

# Add src folder to the Python path so we can import our modules
THIS_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(THIS_DIR, "..", "src")
sys.path.insert(0, SRC_DIR)

from graph import Graph
from heap import MinHeap, MaxHeap
from hashmap import HashMap
from trie import Trie
from utils import Package, parse_network_file


# --- Graph tests ---

def test_graph_add_nodes_and_edges():
    g = Graph()
    g.add_edge("A", "B", 5)
    g.add_edge("B", "C", 3)
    assert g.num_nodes() == 3
    assert g.num_edges() == 2


def test_graph_dijkstra_shortest_path():
    g = Graph()
    g.add_edge("A", "B", 4)
    g.add_edge("A", "C", 2)
    g.add_edge("C", "B", 1)
    path, cost = g.dijkstra("A", "B")
    assert path == ["A", "C", "B"]
    assert cost == 3


def test_graph_dijkstra_no_path():
    g = Graph()
    g.add_node("A")
    g.add_node("B")
    path, cost = g.dijkstra("A", "B")
    assert path is None
    assert cost == float("inf")


def test_graph_cycle_present():
    g = Graph()
    g.add_edge("A", "B", 1)
    g.add_edge("B", "C", 1)
    g.add_edge("C", "A", 1)
    has_cycle, nodes = g.detect_cycles()
    assert has_cycle is True
    assert set(nodes) == {"A", "B", "C"}


def test_graph_cycle_absent():
    g = Graph()
    g.add_edge("A", "B", 1)
    g.add_edge("B", "C", 1)
    has_cycle, _ = g.detect_cycles()
    assert has_cycle is False


def test_graph_connected_components():
    g = Graph()
    g.add_edge("A", "B", 1)
    g.add_node("C")
    g.add_edge("D", "E", 1)
    # Components: {A, B}, {C}, {D, E} -> 3
    assert g.connected_components() == 3


# --- Heap tests ---

def test_minheap_pop_order():
    h = MinHeap()
    for val in [(5, "a"), (1, "b"), (3, "c"), (2, "d")]:
        h.push(val)
    popped = []
    while not h.is_empty():
        popped.append(h.pop()[0])
    assert popped == [1, 2, 3, 5]


def test_maxheap_dispatch_by_priority():
    h = MaxHeap()
    h.enqueue(Package("P1", 3, "X", 1.0))
    h.enqueue(Package("P2", 9, "Y", 2.0))
    h.enqueue(Package("P3", 7, "Z", 3.0))
    assert h.dequeue().package_id == "P2"
    assert h.dequeue().package_id == "P3"
    assert h.dequeue().package_id == "P1"


# --- HashMap tests ---

def test_hashmap_insert_and_search():
    m = HashMap()
    m.insert("alpha", 1)
    m.insert("beta", 2)
    assert m.search("alpha") == 1
    assert m.search("beta") == 2
    assert m.search("gamma") is None


def test_hashmap_delete():
    m = HashMap()
    m.insert("x", 100)
    assert m.delete("x") is True
    assert m.search("x") is None
    assert m.delete("x") is False


def test_hashmap_resize_preserves_entries():
    # Force a resize by pushing load factor above 0.7
    m = HashMap(initial_capacity=4)
    for i in range(10):
        m.insert("key" + str(i), i)
    # Capacity should have grown
    assert m.capacity > 4
    # Every value should still be retrievable after the rehash
    for i in range(10):
        assert m.search("key" + str(i)) == i


# --- Trie tests ---

def test_trie_insert_and_search():
    t = Trie()
    t.insert("depot")
    assert t.search("depot") is True
    # "dep" is a valid prefix but not an inserted word
    assert t.search("dep") is False


def test_trie_autocomplete():
    t = Trie()
    for name in ["DepotA", "DepotB", "DepotC", "Warehouse"]:
        t.insert(name)
    results = t.starts_with("Depot")
    assert set(results) == {"DepotA", "DepotB", "DepotC"}


def test_trie_no_match():
    t = Trie()
    t.insert("alpha")
    assert t.starts_with("beta") == []


# --- File parser test ---

def test_parse_network_file(tmp_path):
    # Build a temporary file and verify parsing
    content = "NODES\nA B C\n\nEDGES\nA B 2\nB C 3\n\nPACKAGES\nPKG1 5 C 1.5\n"
    p = tmp_path / "test_network.txt"
    p.write_text(content)

    nodes, edges, packages = parse_network_file(str(p))
    assert nodes == ["A", "B", "C"]
    assert edges == [("A", "B", 2), ("B", "C", 3)]
    assert len(packages) == 1
    assert packages[0].package_id == "PKG1"
    assert packages[0].priority == 5
