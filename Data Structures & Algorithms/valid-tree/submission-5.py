class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges)>n-1:
            return False

        mp=defaultdict(list)
        for v1,v2 in edges:
            mp[v1].append(v2)
            mp[v2].append(v1)

        q=deque([[0,-1]])
        seen={0}
        while q:
            lenQ=len(q)
            for _ in range(lenQ):
                node,parent=q.popleft()
                print(node)
                for nei in mp[node]:
                    if nei==parent:
                        continue
                    if nei in seen:
                        return False
                    q.append([nei,node])
                    seen.add(nei)
        return len(seen)==n
                