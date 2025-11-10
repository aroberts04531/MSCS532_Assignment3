# My Algorithm Performance Report
## Part 1: Randomize Quicksort Analysis
I did a randomize Quicksort chooses a pivot uniformly at random.
Average-case complexity: **0(n log n)**, because each partition step splits the array into expected balanced halves.
Worst case (**0(n2)**) occurs rarely, when pivots are unlucky.

Empirical testing compared:
-Deterministic Quicksort (first-element pivot)
-Randomized Quicksort (random pivot)

on arrays that were random, sorted, reverse, and repeated.

### Observations 
-Randomized Quicksort stayed near 0(n log n) for all cases.
-Deterministic Quicksort slowed drastically on sorted and reverse arrays (worst case).
-Results confirmed theory: random pivot selection avoids predictable bad partitions.

---

###Part 2: Hash Table with Chaining 
Implemented a hash table using **seperate chaining** for collisions.
Operations supported:
- 'insert(key, value)'
- 'search(key)'
- 'delete(key)'

The average-case performance for all operations: **0(1)** under uniform hashing.
The table automatically resizes when the load factor (size / capacity) exceeds to 0.75 to keep performance more efficient.

Testing confirmed that insetion, searching, and deletion have worked correctly. 