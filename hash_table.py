"""
hash_table.py
Hash table implementation with chaining.
"""

class HashTableChaining:
    def __init__(self, initial_capacity=8, load_factor_threshold=0.75):
        # buckets: List of lists; each bucket holds (key, value) pairs
        self.capacity = initial_capacity
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0
        self.load_factor_threshold = load_factor_threshold

    def _hash(self, key):
        """
        Hash function: use Python's built-in hash, make it non-negative, and take modulo capacity.
    
        """
        return (hash(key)& 0x7FFFFFFF) % self.capacity
    
    def _rehash(self, new_capacity):
        """Resize the table to new_capacity and reinsert all the elements"""

        old_buckets = self.buckets
        self.capacity = new_capacity
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0 
        for bucket in old_buckets:
            for (k, v) in bucket:
                self.insert(k, v)

    def _check_load_factor_and_resize(self):
        load_factor = self.size / self.capacity
        if load_factor > self.load_factor_threshold:
            #doubles the capacity
            self._rehash(self.capacity * 2)

    def insert(self, key, value):
        """Insert or update the key-calue pair."""
        index = self._hash(key)
        bucket = self.buckets[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                #update existing
                bucket[i] = (key, value)
                return
            
        # a new key
        bucket.append((key, value))
        self.size += 1
        self._check_load_factor_and_resize()

    def search(self, key):
        """Returns the value for key if found, otherwise None."""
        index = self._hash(key)
        bucket = self.buckets[index]

        for (k, v) in bucket:
            if k == key:
                return v
        return None
    
    def delete(self, key):
        """Removes the key-value pair if it does exist."""
        index = self._hash(key)
        bucket = self.buckets[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.size -= 1
                return True
        return False
if __name__ == "__main__":
        #quick manual testing
        table = HashTableChaining()
        table.insert("apple", 1)
        table.insert("banana", 2)
        table.insert("orange", 3)

        print("apple ->", table.search("apple"))
        print("banana ->", table.search("banana"))
        print("missing->", table.search("missing"))

        table.delete("banana")
        print("banana  after delete->", table.search("banana"))
        print("size:", table.size, "capacity:", table.capacity)
