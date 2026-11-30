import heapq

graph = {
    'A': {'E': 1, 'B': 1},
    'B': {'A': 1, 'C': 1},
    'C': {'B': 1, 'G': 1, 'F': 3, 'J': 4},
    'D': {'E': 5, 'H': 1, 'F': 2, 'K': 1},
    'E': {'A': 1, 'D': 5, 'G': 1},
    'F': {'C': 3, 'D': 2},
    'G': {'C': 1, 'E': 1, 'H': 1},
    'H': {'D': 1, 'G': 1},
    'J': {'C': 4, 'K': 1},
    'K': {'D': 1, 'J': 1}
}

def dijkstra(graph, start, end):
    distances = {node: float('inf') for node in graph}
    parent = {node: None for node in graph}
    distances[start] = 0
    priority_queue = [(0, start)]
    
    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)
        
        if current_distance > distances[current_node]:
            continue
        
        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                parent[neighbor] = current_node
                heapq.heappush(priority_queue, (distance, neighbor))

    path = []
    curr = end
    while curr is not None:
        path.append(curr)
        curr = parent[curr]
    path.reverse()
    
    print("--- Dijkstra ---")
    print("Route:", " -> ".join(path))
    print("Total Cost:", distances[end])

def bellman_ford(graph, start, end):
    distances = {node: float('inf') for node in graph}
    parent = {node: None for node in graph}
    distances[start] = 0

    for _ in range(len(graph) - 1):
        for node in graph:
            for neighbor, weight in graph[node].items():
                if distances[node] + weight < distances[neighbor]:
                    distances[neighbor] = distances[node] + weight
                    parent[neighbor] = node
                    
    path = []
    curr = end
    while curr is not None:
        path.append(curr)
        curr = parent[curr]
    path.reverse()
    
    print("\n--- Bellman-Ford ---")
    print("Route:", " -> ".join(path))
    print("Total Cost:", distances[end])

if __name__ == '__main__':
    src = input("Enter source node: ").upper()
    dest = input("Enter destination node: ").upper()
    print()
    dijkstra(graph, src, dest)
    bellman_ford(graph, src, dest)
