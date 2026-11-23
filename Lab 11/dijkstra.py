# dijkstra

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

        for v, w in adj[u]:
            new_dist = d + w

            if new_dist < dist[v]:
                dist[v] = new_dist
                heapq.heappush(pq, (new_dist, v))

    return dist

adj = [
    [(1, 4), (2, 1)],
    [(3, 1)],
    [(1, 2), (3, 5)],
    []
]

source = 0
print(dijkstra(adj, source))

