# Algorithm Complexity

| Function | Time complexity | Space complexity | Reason |
|---|---:|---:|---|
| binary_search | O(log n) | O(1) | It halves the remaining sorted search range each iteration. |
| merge_sort | O(n log n) | O(n) | It recursively divides the list and merges n items at each level. |
| find_duplicates | O(n) | O(n) | It stores each id once in a dictionary and sorts only duplicate keys. |
| top_k_heaviest | O(n log n) | O(n) | Sorting all parcels is the dominant operation. |
| shortest_route | O((V + E) log V) | O(V) | It processes each vertex and edge with heap operations. |
