"""Core algorithms for parcel and route processing."""

import heapq


def binary_search(sorted_items, target):
    """Return the index of target in a sorted list, or -1 if absent."""
    low = 0
    high = len(sorted_items) - 1
    while low <= high:
        middle = (low + high) // 2
        if sorted_items[middle] == target:
            return middle
        if sorted_items[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1


def merge_sort(items, key=None):
    """Return a stable ascending list sorted by key without changing the input."""
    if key is None:
        key = lambda item: item
    if len(items) <= 1:
        return list(items)

    middle = len(items) // 2
    left = merge_sort(items[:middle], key)
    right = merge_sort(items[middle:], key)
    merged = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if key(left[left_index]) <= key(right[right_index]):
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


def find_duplicates(ids):
    """Return duplicate ids once, sorted ascending."""
    counts = {}
    for item_id in ids:
        counts[item_id] = counts.get(item_id, 0) + 1
    return sorted(item_id for item_id, count in counts.items() if count > 1)


def top_k_heaviest(parcels, k):
    """Return up to k parcel ids, ordered by weight descending and id ascending."""
    if k <= 0:
        return []
    ordered = sorted(parcels, key=lambda parcel: (-parcel[1], parcel[0]))
    return [parcel_id for parcel_id, _ in ordered[:k]]


def build_graph(rows):
    """Build an undirected graph from town-road rows."""
    graph = {}
    for town_a, town_b, km in rows:
        graph.setdefault(town_a, {})[town_b] = km
        graph.setdefault(town_b, {})[town_a] = km
    return graph


def shortest_route(graph, start, end):
    """Return the shortest Dijkstra route and total distance."""
    if start not in graph:
        raise ValueError("Unknown town: " + str(start))
    if end not in graph:
        raise ValueError("Unknown town: " + str(end))
    if start == end:
        return 0, [start]

    distances = {start: 0}
    previous = {}
    queue = [(0, start)]

    while queue:
        distance, town = heapq.heappop(queue)
        if distance != distances.get(town):
            continue
        if town == end:
            break
        for neighbour, km in graph[town].items():
            new_distance = distance + km
            if new_distance < distances.get(neighbour, float("inf")):
                distances[neighbour] = new_distance
                previous[neighbour] = town
                heapq.heappush(queue, (new_distance, neighbour))

    if end not in distances:
        return None, []

    route = [end]
    while route[-1] != start:
        route.append(previous[route[-1]])
    route.reverse()
    return distances[end], route
