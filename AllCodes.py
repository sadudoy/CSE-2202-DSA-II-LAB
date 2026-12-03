# ═══════════════════════════════════════════════════════════
# 1. Fibonacci — Recursion
# ═══════════════════════════════════════════════════════════
n = int(input("enter n: "))

def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

print("Fibonacci is:", fibonacci(n))


# ═══════════════════════════════════════════════════════════
# 2. Fibonacci — Memoization
# ═══════════════════════════════════════════════════════════
n = int(input("enter n: "))
dp = [-1] * (n + 1)

def fibonacci(n, dp):
    if n <= 1:
        return n
    if dp[n] != -1:
        return dp[n]
    dp[n] = fibonacci(n - 1, dp) + fibonacci(n - 2, dp)
    return dp[n]

print("Fibonacci is:", fibonacci(n, dp))


# ═══════════════════════════════════════════════════════════
# 3. Fibonacci — Tabulation
# ═══════════════════════════════════════════════════════════
n = int(input("enter n: "))
dp = [-1] * (n + 1)
dp[0] = 0
dp[1] = 1

def fib(dp):
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]

print("Fibonacci is:", fib(dp))


# ═══════════════════════════════════════════════════════════
# 4. Fibonacci — Tabulation (O(1) space)
# ═══════════════════════════════════════════════════════════
n = int(input("enter n: "))

if n == 0:
    ans = 0
elif n == 1:
    ans = 1
else:
    prev1 = 0
    prev2 = 1
    current = prev1 + prev2
    for i in range(2, n + 1):
        current = prev1 + prev2
        prev1 = prev2
        prev2 = current
    ans = current

print("Fibonacci is:", ans)


# ═══════════════════════════════════════════════════════════
# 5. 0/1 Knapsack
# ═══════════════════════════════════════════════════════════
n = int(input("enter number of items: "))
p = []
w = []
for i in range(n):
    p.append(int(input(f"profit of item {i}: ")))
    w.append(int(input(f"weight of item {i}: ")))
capacity = int(input("enter capacity: "))

def zero_one_knapsack(p, w, capacity):
    n = len(w)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, capacity + 1):
            if j < w[i - 1]:
                dp[i][j] = dp[i - 1][j]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - w[i - 1]] + p[i - 1])
    return dp[n][capacity]

print("Max profit:", zero_one_knapsack(p, w, capacity))


# ═══════════════════════════════════════════════════════════
# 6. BFS
# ═══════════════════════════════════════════════════════════

from collections import defaultdict, deque

m = int(input("enter total edges: "))
n = int(input("enter total nodes: "))
edges = []
for x in range(m):
    u = int(input())
    v = int(input())
    edges.append((u, v))
start = int(input("enter start node: "))

def bfs(n, edges, start):
    # Build graph
    adj = defaultdict(list)
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    # BFS logic
    visited = [False] * n
    visited[start] = True
    q = deque([start])
    result = []

    while q:
        s = q.popleft()
        result.append(s)
        for u in adj[s]:
            if not visited[u]:
                visited[u] = True
                q.append(u)
                
    return result

print("BFS:", bfs(n, edges, start))


# ═══════════════════════════════════════════════════════════
# 7. DFS
# ═══════════════════════════════════════════════════════════
from collections import defaultdict

m = int(input("enter total edges: "))
n = int(input("enter total nodes: "))
edges = []
for x in range(m):
    u = int(input())
    v = int(input())
    edges.append((u, v))
start = int(input("enter start node: "))

adj = defaultdict(list)
for u, v in edges:
    adj[u].append(v)
    adj[v].append(u)

visited = [False] * n
traversal = []

def dfs(s):
    if visited[s]:
        return
    visited[s] = True
    traversal.append(s)
    for i in adj[s]:
        dfs(i)

dfs(start)
print("DFS:", traversal)


# ═══════════════════════════════════════════════════════════
# 8. LCS — Longest Common Subsequence
# ═══════════════════════════════════════════════════════════
s1 = input("enter first string: ")
s2 = input("enter second string: ")

def lcs(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]

print("LCS length:", lcs(s1, s2))


# ═══════════════════════════════════════════════════════════
# 9. Dijkstra
# ═══════════════════════════════════════════════════════════
import heapq

m = int(input("enter total edges: "))
n = int(input("enter total nodes: "))
edges = []
for x in range(m):
    u = int(input())
    v = int(input())
    w = int(input())
    edges.append((u, v, w))
source = int(input("enter source node: "))

adj = [[] for _ in range(n)]
for u, v, w in edges:
    adj[u].append((v, w))
    adj[v].append((u, w))

pq = []
dist = [float('inf')] * n
dist[source] = 0
heapq.heappush(pq, (0, source))

while pq:
    d, u = heapq.heappop(pq)
    if d > dist[u]:
        continue
    for v, w in adj[u]:
        if d + w < dist[v]:
            dist[v] = d + w
            heapq.heappush(pq, (dist[v], v))

print("Shortest distances:", dist)


# ═══════════════════════════════════════════════════════════
# 10. Prim's — Minimum Spanning Tree
# ═══════════════════════════════════════════════════════════
import heapq

m = int(input("enter total edges: "))
n = int(input("enter total nodes: "))
edges = []
for x in range(m):
    u = int(input())
    v = int(input())
    w = int(input())
    edges.append((u, v, w))

adj = [[] for _ in range(n)]
for u, v, w in edges:
    adj[u].append((v, w))
    adj[v].append((u, w))

visited = [False] * n
visited[0] = True
pq = []
for v, w in adj[0]:
    heapq.heappush(pq, (w, 0, v))

mst_weight = 0
mst_edges = []

while pq:
    w, s, d = heapq.heappop(pq)
    if visited[d]:
        continue
    visited[d] = True
    mst_weight += w
    mst_edges.append((s, d, w))
    for v, wt in adj[d]:
        if not visited[v]:
            heapq.heappush(pq, (wt, d, v))

print("MST edges:", mst_edges)
print("MST weight:", mst_weight)