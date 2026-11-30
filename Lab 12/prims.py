import heapq

def prims(graph):
    n = len(graph)

    visited = [False] * n
    visited[0] = True

    pq = []

    for dest, weight in graph[0]:
        heapq.heappush(pq, (weight, 0, dest))

    while pq:
        weight, s, d = heapq.heappop(pq)
        if visited[d] == True:
            continue
        visited[d] = True
        for dest, weight in graph[d]:
            heapq.heappush(pq, (weight, d, dest))


graph = [
    [(1, 2), (3, 4)],
    [(0, 2), (2, 1)],
    [(1, 1), (4, 5)],
    [(0, 4), (4, 3)],
    [(2, 5), (3, 3)]
]

prims(graph)
