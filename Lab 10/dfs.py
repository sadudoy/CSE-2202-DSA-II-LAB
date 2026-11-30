from collections import defaultdict

def dfsImpl(n, edges):
    adj_list = defaultdict(list)
    for i, j in edges:
        adj_list[i].append(j)
        adj_list[j].append(i)

    visited = [False] * (n + 1)
    traversal = []

    def dfs(s):
        if visited[s]:
            return
        visited[s] = True
        traversal.append(s)
        for i in adj_list[s]:
            dfs(i)

    dfs(1)
    return traversal

n = 5
edges = [(1, 2), (1, 4), (2, 3), (2, 5), (3, 5), (4, 5)]
print(dfsImpl(n, edges))   # [1, 2, 3, 5, 4]
