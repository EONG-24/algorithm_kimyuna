class DisjointSet:
    def __init__(self, size):
        self.parent = [i for i in range(size)]

    def find(self, x):
        if x != self.parent[x]:
            self.parent[x] = self.find(self.parent[x])  # 경로 압축
        return self.parent[x]

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)
        if rootX != rootY:
            self.parent[rootY] = rootX
            return True      # 합쳐짐 (사이클 아님)
        return False         # 이미 같은 집합 (사이클)


def kruskal(n, edges):
    """n: 정점 수(0 ~ n-1), edges: (가중치, u, v) 리스트"""
    ds = DisjointSet(n)
    mst, total = [], 0
    for w, u, v in sorted(edges):          # 가중치 오름차순
        if ds.union(u, v):                 # 사이클이 안 생기면 선택
            mst.append((u, v, w))
            total += w
            if len(mst) == n - 1:          # 간선 n-1개면 완성
                break
    return mst, total


if __name__ == "__main__":
    edges = [
        (4, 0, 1), (8, 0, 2), (2, 1, 2),
        (6, 1, 3), (3, 2, 3), (5, 2, 4),
        (9, 3, 4),
    ]
    mst, total = kruskal(5, edges)
    print("선택된 간선 (u, v, 가중치):")
    for u, v, w in mst:
        print(f"  {u} - {v} : {w}")
    print("MST 총 가중치:", total)
