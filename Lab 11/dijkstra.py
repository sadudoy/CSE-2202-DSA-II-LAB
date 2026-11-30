import heapq

def dijkstra(adj, source):
    N = len(adj)
    pq = []
    dist = [float('inf')] * N
    dist[source] = 0
    heapq.heappush(pq, (0, source))

    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for x in adj[u]:
            v = x[0]
            weight = x[1]
            if d + weight < dist[v]:
                dist[v] = d + weight
                heapq.heappush(pq, (dist[v], v))

    return dist

adj = [
    [(1, 4), (2, 8)],
    [(0, 4)],
    [(4, 6)],
    [(2, 3)],
    [(0, 8)],
    [(3, 2)],
    [(1, 3)],
    [(2, 2), (4, 10)],
    [(1, 6)],
    [(3, 10)]
]

source = 0
print(dijkstra(adj, source))
