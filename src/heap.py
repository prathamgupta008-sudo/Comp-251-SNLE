# Custom heap implementations. We do NOT use Python's heapq here because the
# project spec requires us to build these by hand.


class MinHeap:
    """Minimum heap stored in an array.

    Stores tuples; the first element of each tuple is the key to compare on.
    Used for Dijkstra with (distance, node) tuples.
    """

    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def peek(self):
        # Return the smallest item without removing it
        if self.is_empty():
            return None
        return self.items[0]

    def push(self, item):
        # Append to the end, then sift the new item up to its proper spot
        self.items.append(item)
        self._sift_up(len(self.items) - 1)

    def pop(self):
        # Remove and return the smallest item (root of the heap)
        if self.is_empty():
            return None
        smallest = self.items[0]
        last = self.items.pop()
        if len(self.items) > 0:
            self.items[0] = last
            self._sift_down(0)
        return smallest

    def _sift_up(self, index):
        # Swap with parent while we are smaller than the parent
        while index > 0:
            parent = (index - 1) // 2
            if self.items[index] < self.items[parent]:
                self.items[index], self.items[parent] = self.items[parent], self.items[index]
                index = parent
            else:
                break

    def _sift_down(self, index):
        # Swap with the smaller child while one of our children is smaller than us
        n = len(self.items)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index

            if left < n and self.items[left] < self.items[smallest]:
                smallest = left
            if right < n and self.items[right] < self.items[smallest]:
                smallest = right

            if smallest != index:
                self.items[index], self.items[smallest] = self.items[smallest], self.items[index]
                index = smallest
            else:
                break

    def __len__(self):
        return len(self.items)


class MaxHeap:
    """Maximum heap used as the package dispatch priority queue.

    Stores Package objects; comparison uses the .priority attribute
    (higher priority goes to the top of the heap).
    """

    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def peek(self):
        # Look at the highest-priority package without removing it
        if self.is_empty():
            return None
        return self.items[0]

    def enqueue(self, package):
        # Append, then sift up by priority
        self.items.append(package)
        self._sift_up(len(self.items) - 1)

    def dequeue(self):
        # Remove and return the highest-priority package
        if self.is_empty():
            return None
        top = self.items[0]
        last = self.items.pop()
        if len(self.items) > 0:
            self.items[0] = last
            self._sift_down(0)
        return top

    def _sift_up(self, index):
        # Parent should have higher priority; if not, swap upward
        while index > 0:
            parent = (index - 1) // 2
            if self.items[index].priority > self.items[parent].priority:
                self.items[index], self.items[parent] = self.items[parent], self.items[index]
                index = parent
            else:
                break

    def _sift_down(self, index):
        # Swap with the larger child while a child has higher priority than us
        n = len(self.items)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            largest = index

            if left < n and self.items[left].priority > self.items[largest].priority:
                largest = left
            if right < n and self.items[right].priority > self.items[largest].priority:
                largest = right

            if largest != index:
                self.items[index], self.items[largest] = self.items[largest], self.items[index]
                index = largest
            else:
                break

    def __len__(self):
        return len(self.items)
