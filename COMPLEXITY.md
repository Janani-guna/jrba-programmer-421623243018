# Algorithm Complexity

| Function | Time complexity | Space complexity | Reason |
|---|---:|---:|---|
| binary_search | O(log n) | O(1) | It halves the remaining sorted search range on each iteration. |
| merge_sort | O(n log n) | O(n) | It splits recursively and merges n items at each of log n levels. |
| find_duplicates | O(n) | O(n) | It records each id once in a dictionary and sorts only the duplicated keys. |
| top_k_heaviest | O(n log n) | O(n) | Sorting all parcels is the dominant operation. |
| shortest_route | O((V + E) log V) | O(V) | Heap operations cost O(log V), and each vertex and edge is processed. |
