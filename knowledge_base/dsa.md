# Data Structures and Algorithms

## Q: What is the difference between an array and a linked list?
- id: dsa-01
- difficulty: easy
- keywords: contiguous, memory, index, O(1), insertion, pointer, node, dynamic, traversal, deletion
**Model answer:** An array stores elements in contiguous memory, so access by index is O(1), but insertion and deletion in the middle are O(n) because elements must shift, and its size is usually fixed. A linked list stores nodes connected by pointers, so insertion or deletion is O(1) once you have the node, but access needs O(n) traversal and it uses extra memory for pointers.

## Q: Explain the difference between a stack and a queue.
- id: dsa-02
- difficulty: easy
- keywords: LIFO, FIFO, push, pop, enqueue, dequeue, last in, first in, undo, scheduling
**Model answer:** A stack is LIFO, last in first out, with push and pop at one end, used for function calls, undo and expression evaluation. A queue is FIFO, first in first out, with enqueue at the back and dequeue at the front, used for scheduling, buffering and breadth first search.

## Q: How does binary search work and what is its time complexity?
- id: dsa-03
- difficulty: easy
- keywords: sorted, middle, half, O(log n), low, high, divide, compare, eliminate
**Model answer:** Binary search works on a sorted array. It compares the target with the middle element and discards half of the range each step, moving low or high accordingly until the element is found or the range is empty. Its time complexity is O(log n) and the space is O(1) when done iteratively.

## Q: What is Big-O notation? Compare O(1), O(n), O(log n) and O(n^2).
- id: dsa-04
- difficulty: medium
- keywords: upper bound, growth, input size, worst case, constant, linear, logarithmic, quadratic, nested loop, scalability
**Model answer:** Big-O describes how an algorithm's running time or space grows with input size, usually as a worst-case upper bound. O(1) is constant, O(log n) grows very slowly like binary search, O(n) is linear like a single loop, and O(n^2) is quadratic like nested loops. It helps compare scalability regardless of hardware.

## Q: How does a hash table handle collisions?
- id: dsa-05
- difficulty: medium
- keywords: hash function, chaining, open addressing, linear probing, bucket, load factor, resize, linked list, O(1)
**Model answer:** A hash table maps keys to buckets using a hash function. When two keys land in the same bucket, that is a collision. Chaining stores colliding items in a linked list per bucket, while open addressing probes for another free slot, for example with linear probing. Keeping the load factor low and resizing keeps operations near O(1) on average.

## Q: Compare BFS and DFS. When would you use each?
- id: dsa-06
- difficulty: medium
- keywords: queue, stack, level, shortest path, depth, recursion, backtracking, visited, graph, traversal
**Model answer:** BFS explores a graph level by level using a queue, so it finds the shortest path in an unweighted graph. DFS goes as deep as possible first using a stack or recursion, which suits backtracking, cycle detection and topological sorting. Both run in O(V+E) and both need a visited set to avoid loops.

## Q: Compare quicksort and merge sort.
- id: dsa-07
- difficulty: hard
- keywords: pivot, divide and conquer, O(n log n), worst case, O(n^2), stable, in-place, extra space, merge
**Model answer:** Both are divide and conquer with O(n log n) average time. Quicksort picks a pivot and partitions in place, so it needs little extra space and is fast in practice, but its worst case is O(n^2) with bad pivots and it is not stable. Merge sort always runs in O(n log n), is stable, but needs O(n) extra space for merging.

## Q: What is dynamic programming? Explain with the Fibonacci example.
- id: dsa-08
- difficulty: hard
- keywords: overlapping subproblems, optimal substructure, memoization, tabulation, cache, recursion, exponential, O(n)
**Model answer:** Dynamic programming solves problems with overlapping subproblems and optimal substructure by storing results so each subproblem is solved once. Naive recursive Fibonacci is exponential because it recomputes values. With memoization, a top-down cache, or tabulation, a bottom-up table, it runs in O(n).
