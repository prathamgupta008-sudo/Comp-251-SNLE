# Custom hash map using separate chaining for collision handling.
# Resizes (doubles) when the load factor exceeds 0.7.


class HashMap:
    """Hash map with separate chaining.

    Each bucket is a list of (key, value) pairs. We use Python's built-in
    hash() to turn a key into an integer, then mod by the current capacity
    to find which bucket it goes into. If two keys land in the same bucket
    (a collision) we just append to the bucket's list.
    """

    def __init__(self, initial_capacity=8):
        self.capacity = initial_capacity
        self.size = 0
        # Build an empty bucket list of the right size
        self.buckets = []
        for i in range(self.capacity):
            self.buckets.append([])
        self.load_threshold = 0.7

    def _bucket_index(self, key):
        # Convert a key into a bucket index
        return hash(key) % self.capacity

    def insert(self, key, value):
        # Add or update a key -> value mapping. If the load factor gets
        # above the threshold after insertion, resize.
        index = self._bucket_index(key)
        bucket = self.buckets[index]

        # If the key is already in this bucket, update its value
        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket[i] = (key, value)
                return

        # Otherwise append a new pair
        bucket.append((key, value))
        self.size += 1

        # Resize if the map is getting crowded
        if self.size / self.capacity > self.load_threshold:
            self._resize()

    def search(self, key):
        # Look up the value for a key, return None if missing
        index = self._bucket_index(key)
        bucket = self.buckets[index]
        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        return None

    def delete(self, key):
        # Remove a key; return True if it existed, False otherwise
        index = self._bucket_index(key)
        bucket = self.buckets[index]
        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket.pop(i)
                self.size -= 1
                return True
        return False

    def contains(self, key):
        return self.search(key) is not None

    def keys(self):
        # Collect every key currently in the map
        result = []
        for bucket in self.buckets:
            for pair in bucket:
                result.append(pair[0])
        return result

    def load_factor(self):
        return self.size / self.capacity

    def _resize(self):
        # Double the capacity and rehash every entry into the new buckets
        old_buckets = self.buckets
        self.capacity = self.capacity * 2
        self.buckets = []
        for i in range(self.capacity):
            self.buckets.append([])
        self.size = 0

        for bucket in old_buckets:
            for pair in bucket:
                self.insert(pair[0], pair[1])

    def __len__(self):
        return self.size
