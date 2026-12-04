"""
# [1] Disjoint Set 

class DisjointSet:
    def __init__(self, size):
        self.parent = [i for i in range(size)]

    def find(self, x):
        while x != self.parent[x]:
            x = self.parent[x]
        return x

    def union(self, x, y):
        rootX, rootY = self.find(x), self.find(y)
        if rootX != rootY:
            self.parent[rootY] = rootX

ds = DisjointSet(10)
ds.union(1, 2)
print(ds.find(2))  # 1
"""


"""
# [2] Kruskal 

class DisjointSet:
    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}
    def find(self, x):
        while x != self.parent[x]:
            x = self.parent[x]
        return x
    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx != ry:
            self.parent[ry] = rx

def kruskal(vertices, edges):
    ds = DisjointSet(vertices)
    MST = []
    for w, u, v in sorted(edges):      # 간선을 weight 오름차순 정렬
        if ds.find(u) != ds.find(v):   # 사이클 안 생기면 추가
            MST.append((u, v, w))
            ds.union(u, v)
    return MST

# 테스트 (그래프: 비용, u, v)
V = ['A', 'B', 'C', 'D', 'E']
E = [(100,'A','B'), (89,'A','C'), (77,'A','D'), (55,'B','D'), (111,'B','E'), (32,'C','D'), (99,'D','E')]
print(kruskal(V, E))  # [('C', 'D', 32), ('B', 'D', 55), ('A', 'D', 77), ('D', 'E', 99)]
"""


"""
# [3] Prim heapq 버전 
import heapq

def prim(graph, r):
    MST = []
    d = {v: 999999 for v in graph}
    tree = {v: None for v in graph}
    d[r] = 0
    pq = [(0, r)]                       # (비용, 노드) 최소 힙

    while pq:
        cost, u = heapq.heappop(pq)     # d값이 가장 작은 노드 꺼내기
        if u in MST:
            continue
        MST.append(u)

        for v, w in graph[u]:
            if v not in MST and w < d[v]:
                d[v] = w
                tree[v] = u
                heapq.heappush(pq, (w, v))

    return MST, d, tree

# 테스트 시작 노드 A
graph = {
    'A': [('B',100), ('C',89), ('D',77)],
    'B': [('A',100), ('D',55), ('E',111)],
    'C': [('A',89), ('D',32)],
    'D': [('A',77), ('B',55), ('C',32), ('E',99)],
    'E': [('B',111), ('D',99)]
}
print(prim(graph, 'A'))
# (['A', 'D', 'C', 'B', 'E'], {'A': 0, 'B': 55, 'C': 32, 'D': 77, 'E': 99}, {'A': None, 'B': 'D', 'C': 'D', 'D': 'A', 'E': 'D'})
"""


"""
# [4] Dijkstra heapq 버전
import heapq

def dijkstra(graph, r):
    S = []
    d = {v: 999999 for v in graph}
    prev = {v: None for v in graph}
    d[r] = 0
    pq = [(0, r)]                       # (누적거리, 노드) 최소 힙

    while pq:
        dist, u = heapq.heappop(pq)     # d값이 가장 작은 노드 꺼내기
        if u in S:
            continue
        S.append(u)

        for v, w in graph[u]:
            if v not in S and d[u] + w < d[v]:  # Prim과 여기만 다름!
                d[v] = d[u] + w
                prev[v] = u
                heapq.heappush(pq, (d[v], v))

    return S, d, prev

# 테스트 (시작 노드 B: B->A->E)
graph = {
    'B': [('A',35), ('F',150)],
    'A': [('E',247)],
    'F': [('E',82)],
    'E': []
}
print(dijkstra(graph, 'B'))
# (['B', 'A', 'F', 'E'], {'B': 0, 'A': 35, 'F': 150, 'E': 232}, {'B': None, 'A': 'B', 'F': 'B', 'E': 'F'})
"""