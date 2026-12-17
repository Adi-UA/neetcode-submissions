class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        mp=defaultdict(list)
        for v1,v2 in edges:
            mp[v1].append(v2)
            mp[v2].append(v1)
        def visitConnectors(node):
            if node in seen:
                return
            seen.add(node)
            for nei in mp[node]:
                visitConnectors(nei)
        res=0
        seen=set()
        for i in range(n):
            if i not in seen:
                res+=1
            visitConnectors(i)
        return res
            
        