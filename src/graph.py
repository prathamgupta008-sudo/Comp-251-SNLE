# Directed weighted graph using an adjacency list.
# Implements Dijkstra's algorithm (with our custom MinHeap) and DFS-based
# cycle detection using three-color marking.

from heap import MinHeap


class Graph:
    """Directed weighted graph.

    The adjacency list is a dictionary:
        adj_list[node] -> list of (neighbor, weight) tuples
    """

    def __init__(self):
        self.adj_list = {}

    def add_node(self, name):
        # Create an empty neighbor list if the node isn't there yet
        if name not in self.adj_list:
            self.adj_list[name] = []

    def add_edge(self, source, destination, weight):
        # Add a directed edge from source to destination
        self.add_node(source)
        self.add_node(destination)
        self.adj_list[source].append((destination, weight))

    def num_nodes(self):
        return len(self.adj_list)

    def num_edges(self):
        # Total outgoing edges across the whole graph
        total = 0
        for node in self.adj_list:
            total += len(self.adj_list[node])
        return total

    def get_nodes(self):
        return list(self.adj_list.keys())

    def connected_components(self):
        # Count components treating edges as undirected. To do this we first
        # build an undirected version of the graph (neighbors in both
        # directions), then run BFS starting from each unvisited node.
        undirected = {}
        for node in self.adj_list:
            undirected[node] = set()
        for node in self.adj_list:
            for neighbor, _ in self.adj_list[node]:
                undirected[node].add(neighbor)
                if neighbor not in undirected:
                    undirected[neighbor] = set()
                undirected[neighbor].add(node)

        visited = set()
        components = 0

        for start in undirected:
            if start in visited:
                continue
            components += 1
            # Basic BFS from this unvisited node
            queue = [start]
            while len(queue) > 0:
                current = queue.pop(0)
                if current in visited:
                    continue
                visited.add(current)
                for neighbor in undirected[current]:
                    if neighbor not in visited:
                        queue.append(neighbor)

        return components

    def dijkstra(self, source, destination):
        """Shortest path from source to destination.

        Returns (path_as_list, total_cost). If no path exists (or the
        source/destination aren't in the graph), returns (None, inf).
        """
        if source not in self.adj_list or destination not in self.adj_list:
            return None, float("inf")

        # Set all distances to infinity except the source
        distances = {}
        previous = {}
        for node in self.adj_list:
            distances[node] = float("inf")
            previous[node] = None
        distances[source] = 0

        # MinHeap stores (distance, node). Pop always gives the closest
        # unvisited node.
        heap = MinHeap()
        heap.push((0, source))

        while not heap.is_empty():
            current_dist, current = heap.pop()

            # Skip if we've already found a shorter way to this node.
            # (We never decrease-key, we just push a new entry, so the heap
            # can contain stale entries.)
            if current_dist > distances[current]:
                continue

            # Early exit if we've reached the destination
            if current == destination:
                break

            # Relax each outgoing edge from this node
            for neighbor, weight in self.adj_list[current]:
                new_dist = current_dist + weight
                if new_dist < distances[neighbor]:
                    distances[neighbor] = new_dist
                    previous[neighbor] = current
                    heap.push((new_dist, neighbor))

        # If destination is still at infinity, no path was found
        if distances[destination] == float("inf"):
            return None, float("inf")

        # Walk backwards from destination using `previous` to rebuild the path
        path = []
        node = destination
        while node is not None:
            path.append(node)
            node = previous[node]
        path.reverse()

        return path, distances[destination]

    def detect_cycles(self):
        """Detect cycles using DFS with WHITE / GRAY / BLACK coloring.

        WHITE  = not visited yet
        GRAY   = currently in the DFS recursion stack
        BLACK  = fully explored

        If during DFS we see an edge into a GRAY node, that's a back edge
        and the graph contains a cycle.

        Returns (has_cycle, sorted_list_of_nodes_in_cycles).
        """
        WHITE = 0
        GRAY = 1
        BLACK = 2

        color = {}
        for node in self.adj_list:
            color[node] = WHITE

        cycle_nodes = set()

        def dfs(node, stack):
            # Mark as currently-being-explored and push onto the current path
            color[node] = GRAY
            stack.append(node)

            for neighbor, _ in self.adj_list[node]:
                if color[neighbor] == GRAY:
                    # Back edge! Everything from neighbor's position in the
                    # stack onward is part of a cycle.
                    if neighbor in stack:
                        idx = stack.index(neighbor)
                        for n in stack[idx:]:
                            cycle_nodes.add(n)
                elif color[neighbor] == WHITE:
                    dfs(neighbor, stack)

            # Done exploring; pop off the stack and mark fully processed
            stack.pop()
            color[node] = BLACK

        # Run DFS from each unvisited node so disconnected parts get checked
        for node in self.adj_list:
            if color[node] == WHITE:
                dfs(node, [])

        has_cycle = len(cycle_nodes) > 0
        return has_cycle, sorted(cycle_nodes)
