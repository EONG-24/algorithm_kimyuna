import heapq

# ---------- Kruskal (Union-Find) ----------
def find(parent, x):
    if parent[x] != x:
        parent[x] = find(parent, parent[x])   # 경로 압축
    return parent[x]

def union(parent, rank, a, b):
    ra, rb = find(parent, a), find(parent, b)
    if ra == rb:
        return False                           # 같은 집합 → 사이클
    if rank[ra] < rank[rb]:
        ra, rb = rb, ra
    parent[rb] = ra
    if rank[ra] == rank[rb]:
        rank[ra] += 1
    return True

def kruskal(n, edges):                         # edges: (w, u, v), 정점 0..n-1
    parent = list(range(n))
    rank = [0] * n
    mst, total = [], 0
    for w, u, v in sorted(edges):              # 가중치 오름차순
        if union(parent, rank, u, v):
            mst.append((u, v, w))
            total += w
            if len(mst) == n - 1:
                break
    return total, mst

# ---------- Prim (최소 힙) ----------
def prim(n, graph, start=0):                   # graph[u] = [(v, w), ...]
    visited = [False] * n
    heap = [(0, start, -1)]                    # (가중치, 정점, 부모)
    mst, total = [], 0
    while heap:
        w, u, p = heapq.heappop(heap)
        if visited[u]:
            continue
        visited[u] = True
        total += w
        if p != -1:
            mst.append((p, u, w))
        for v, wt in graph[u]:
            if not visited[v]:
                heapq.heappush(heap, (wt, v, u))
    return total, mst

# ---------- Dijkstra (최소 힙) ----------
def dijkstra(n, graph, src):
    INF = float('inf')
    dist = [INF] * n
    prev = [-1] * n
    dist[src] = 0
    heap = [(0, src)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:                        # 오래된 항목은 스킵
            continue
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:          # relaxation
                dist[v] = dist[u] + w
                prev[v] = u
                heapq.heappush(heap, (dist[v], v))
    return dist, prev

def path(prev, t):                             # 경로 복원
    p = []
    while t != -1:
        p.append(t); t = prev[t]
    return p[::-1]

# ---------- 테스트 ----------
n = 5
edges = [(2,0,1),(3,0,3),(1,1,2),(4,1,3),(5,2,4),(6,3,4)]
g = [[] for _ in range(n)]
for w, u, v in edges:                          # 무방향 그래프
    g[u].append((v, w)); g[v].append((u, w))

print(kruskal(n, edges))   # (11, [(1,2,1),(0,1,2),(0,3,3),(2,4,5)])
print(prim(n, g))          # (11, [...])  MST 가중치 합 11
d, p = dijkstra(n, g, 0)
print(d, path(p, 4))       # [0,2,3,3,8] [0,1,2,4]
