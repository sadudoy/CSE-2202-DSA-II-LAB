from collections import deque

def bfs(graph, start):
    visited = set([start])
    queue = deque([start])
    while queue:
        node = queue.popleft()
        print(node, end=" ")
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

graph = [
    [1, 2],
    [0, 3],
    [0, 4],
    [1, 0],
    [2, 0]
]
bfs(graph, 0)
print()

from collections import deque

def bfs(graph, start):
    visited = [False] * len(graph)
    queue = deque([start])
    visited[start] = True
    while queue:
        node = queue.popleft()
        print(node, end=" ")
        for neighbor in graph[node]:
            if visited[neighbor] is False:
                visited[neighbor] = True
                queue.append(neighbor)

graph = [
    [1, 2],
    [0, 3],
    [0, 4],
    [1, 0],
    [2, 0]
]
bfs(graph, 0)
print()

from collections import deque

def dfs(graph, start, visited=None):
    if visited is None:
        visited = [False] * len(graph)
    visited[start] = True
    print(start, end=" ")
    for neighbor in graph[start]:
        if visited[neighbor] is False:
            dfs(graph, neighbor, visited)

graph = [
    [1, 2],
    [0, 3],
    [0, 4],
    [1, 0],
    [2, 0]
]
dfs(graph, 0)
