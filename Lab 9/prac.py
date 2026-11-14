# s1 = "ABCHJFHD"
# s2 = "ACBLDKLA"

# l1 = len(s1)
# l2 = len(s2)

# row = len[s1]-1
# col = len[s2]-1


# dp = [[-1 for i in range (col)] for i in range (rows)]

# def lcs(s1, s2, l1, l2 ):
#     if(l1 == 0 or l2 == 0):
#         return 0
#     if s1[l1-1] == s2[l2-1]:
#         return 1 + lcs(s1, s2, l1-1, l2 - 1)
#     else:
#         return max(lcs(s1, s2, l1-1, l2), lcs(s1, s2, l1, l2-1))
        
# print(lcs(s1, s2, len(s1), len(s2)))

# 





from collections import deque

def bfs(graph, start):
    visited = set([start])
    queue = deque([start])
    
    while queue:
        node = queue.popleft()
        print(node, end=" ") # Process the current node
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

# Example usage
graph = {
    [1, 2],
    [0, 3],
    [0, 4],
    [1,0],
    [2,0]
}

bfs(graph, 0)





from collections import deque
def bfs(graph, start):
    visited = [False] * len(graph)

    queue = deque([start])
    visited[start] = True

    while queue:
        node = queue.pop()
        print (node, " ")

        for neighbor in graph[node]:
            if visited[neighbor] is False:
                visited[neighbor] = True
                queue.append(neighbor)
graph = {
    [1, 2],
    [0, 3],
    [0, 4],
    [1,0],
    [2,0]
}

bfs(graph, 0)





from collections import deque

def dfs(graph, start, visited = None):
    if visited is None:
        visited = [False] * len(graph)

    node = graph[start]
    print(node , end="" )

    for neighbor in graph[start]:
        if visited[neighbor] is False:
            dfs(graph, neighbor, visited)

graph = {
    [1, 2],
    [0, 3],
    [0, 4],
    [1,0],
    [2,0]
}

bfs(graph, 0)
